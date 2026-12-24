"""Threaded TCP client for a local JSON-lines chat protocol.

The portfolio protocol is intentionally different from the classroom system.
Each application message is one JSON object terminated by a newline.
"""

import ipaddress
import json
import socket
import threading


def is_loopback_host(host):
    """Return whether a host is explicitly local to this machine."""
    if host.lower() == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


class ChatClient:
    """Maintain one long-lived connection to the portfolio chat server."""

    def __init__(self, handler):
        self.handler = handler
        self.sock = None
        self._send_lock = threading.Lock()
        self._running = False
        self._recv_buffer = bytearray()
        self._receiver_thread = None

    def connect(self, host, port, user_id, allow_remote=False):
        """Connect, authenticate, and start asynchronous reception.

        Connections are restricted to loopback addresses by default. A caller
        must deliberately pass ``allow_remote=True`` to use another host.
        """
        if self.sock is not None:
            raise ConnectionError("client is already connected")
        if not allow_remote and not is_loopback_host(host):
            raise ConnectionError(
                "remote connections are disabled; use a loopback address"
            )

        try:
            self.sock = socket.create_connection((host, port), timeout=10)
            self._recv_buffer.clear()
            self._send_json({"type": "hello", "user": user_id})
            reply = self._read_json()

            if not isinstance(reply, dict) or reply.get("type") != "accepted":
                if reply is None:
                    reason = "server closed the connection during login"
                elif isinstance(reply, dict) and reply.get("type") == "error":
                    reason = str(reply.get("reason", "login rejected"))
                else:
                    reason = "unexpected login response"
                raise ConnectionError(reason)

            self.sock.settimeout(None)
            self._running = True
            self._receiver_thread = threading.Thread(
                target=self._receive_loop,
                name="portfolio-chat-receiver",
                daemon=True,
            )
            self._receiver_thread.start()
        except (OSError, ValueError, ConnectionError, json.JSONDecodeError):
            self._close_socket()
            raise

    def _send_json(self, message):
        """Send one newline-terminated JSON object atomically."""
        if self.sock is None:
            raise ConnectionError("client is not connected")
        if not isinstance(message, dict):
            raise TypeError("protocol message must be a dictionary")

        data = (
            json.dumps(message, ensure_ascii=False, separators=(",", ":"))
            + "\n"
        ).encode("utf-8")
        with self._send_lock:
            self.sock.sendall(data)

    def _read_line(self):
        """Return one line while retaining later TCP bytes in the buffer."""
        while b"\n" not in self._recv_buffer:
            sock = self.sock
            if sock is None:
                return None
            chunk = sock.recv(4096)
            if not chunk:
                return None
            self._recv_buffer.extend(chunk)
            if len(self._recv_buffer) > 65536:
                raise ValueError("server message exceeds buffer limit")

        raw_line, _, remainder = self._recv_buffer.partition(b"\n")
        self._recv_buffer = bytearray(remainder)
        if raw_line.endswith(b"\r"):
            raw_line = raw_line[:-1]
        return raw_line.decode("utf-8")

    def _read_json(self):
        line = self._read_line()
        if line is None:
            return None
        message = json.loads(line)
        if not isinstance(message, dict):
            raise ValueError("protocol message must be a JSON object")
        return message

    def _close_socket(self):
        sock, self.sock = self.sock, None
        if sock is not None:
            try:
                sock.close()
            except OSError:
                pass

    def _receive_loop(self):
        try:
            while self._running:
                try:
                    message = self._read_json()
                except (UnicodeDecodeError, json.JSONDecodeError, ValueError):
                    self.handler.on_error("server sent an invalid message")
                    continue

                if message is None:
                    break
                self._dispatch(message)
        except OSError:
            pass
        finally:
            if self._running:
                self._running = False
                self._close_socket()
                self.handler.on_disconnect()

    def _dispatch(self, message):
        """Validate one server event and invoke the matching callback."""
        if not isinstance(message, dict):
            self.handler.on_error("malformed server message: <non-object>")
            return

        message_type = message.get("type")
        try:
            if message_type == "message":
                self.handler.on_message(
                    int(message["id"]),
                    str(message["from"]),
                    str(message["to"]),
                    str(message["timestamp"]),
                    str(message["text"]),
                )
            elif message_type == "delivered":
                self.handler.on_ack(
                    int(message["id"]), str(message["timestamp"])
                )
            elif message_type == "peers":
                peers = []
                for peer in message["users"]:
                    user_id = str(peer["user"])
                    online = peer["online"]
                    if not user_id or not isinstance(online, bool):
                        raise ValueError
                    peers.append((user_id, online))
                self.handler.on_users(peers)
            elif message_type == "activity":
                self.handler.on_typing(str(message["from"]))
            elif message_type == "thread_end":
                self.handler.on_history_end(str(message["with"]))
            elif message_type == "error":
                self.handler.on_error(str(message.get("reason", "unknown error")))
            else:
                self.handler.on_error(
                    f"unknown server message: {message_type or '<missing>'}"
                )
        except (KeyError, TypeError, ValueError):
            self.handler.on_error(
                f"malformed server message: {message_type or '<missing>'}"
            )

    def send_message(self, recipient, text):
        self._send_json({"type": "chat", "to": recipient, "text": text})

    def request_users(self):
        self._send_json({"type": "list_peers"})

    def request_history(self, other):
        self._send_json({"type": "fetch_thread", "with": other})

    def send_typing(self, recipient):
        self._send_json({"type": "activity", "to": recipient})

    def disconnect(self):
        sock = self.sock
        if sock is None:
            self._running = False
            return

        self._running = False
        try:
            self._send_json({"type": "close"})
        except OSError:
            pass
        finally:
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            self._close_socket()
            self._recv_buffer.clear()

        thread = self._receiver_thread
        if thread is not None and thread is not threading.current_thread():
            thread.join(timeout=1)
        self._receiver_thread = None

