"""Local multi-user server for the portfolio JSON-lines protocol."""

import argparse
import json
import socketserver
import threading
from dataclasses import dataclass
from datetime import datetime, timezone

from .chat_client import is_loopback_host


def utc_timestamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


@dataclass(frozen=True)
class Message:
    message_id: int
    sender: str
    recipient: str
    timestamp: str
    text: str

    def event(self):
        return {
            "type": "message",
            "id": self.message_id,
            "from": self.sender,
            "to": self.recipient,
            "timestamp": self.timestamp,
            "text": self.text,
        }


class ChatState:
    """Thread-safe in-memory users, connections, and message history."""

    def __init__(self, known_users=None):
        self.lock = threading.RLock()
        self.known_users = set(known_users or {"alice", "bob", "carol"})
        self.online = {}
        self.history = []
        self.pending = {}
        self.next_message_id = 1

    def login(self, user_id, handler):
        with self.lock:
            if not user_id or len(user_id) > 64:
                return "invalid user ID"
            if user_id in self.online:
                return "user already online"
            self.known_users.add(user_id)
            self.online[user_id] = handler
            return None

    def logout(self, user_id, handler):
        with self.lock:
            if self.online.get(user_id) is handler:
                self.online.pop(user_id, None)

    def roster_event(self):
        with self.lock:
            users = [
                {"user": user_id, "online": user_id in self.online}
                for user_id in sorted(self.known_users)
            ]
        return {"type": "peers", "users": users}

    def take_pending(self, user_id):
        with self.lock:
            return self.pending.pop(user_id, [])

    def store_message(self, sender, recipient, text):
        with self.lock:
            if recipient not in self.known_users:
                return None, "unknown recipient"
            if not text:
                return None, "empty message"
            if len(text) > 500:
                return None, "message exceeds 500 characters"

            message = Message(
                self.next_message_id,
                sender,
                recipient,
                utc_timestamp(),
                text,
            )
            self.next_message_id += 1
            self.history.append(message)
            recipient_handler = self.online.get(recipient)
            if recipient_handler is None:
                self.pending.setdefault(recipient, []).append(message)

        if recipient_handler is not None:
            recipient_handler.send_event(message.event())
        return message, None

    def conversation(self, first, second):
        with self.lock:
            return [
                message
                for message in self.history
                if {message.sender, message.recipient} == {first, second}
            ]

    def send_activity(self, sender, recipient):
        with self.lock:
            recipient_handler = self.online.get(recipient)
        if recipient_handler is not None:
            recipient_handler.send_event({"type": "activity", "from": sender})


class ChatRequestHandler(socketserver.StreamRequestHandler):
    """Handle one authenticated local demonstration connection."""

    user_id = None

    @property
    def state(self):
        return self.server.state

    def send_event(self, event):
        try:
            data = (
                json.dumps(event, ensure_ascii=False, separators=(",", ":"))
                + "\n"
            ).encode("utf-8")
            with self.server.write_lock:
                self.wfile.write(data)
                self.wfile.flush()
        except (OSError, TypeError, ValueError):
            pass

    def read_event(self):
        raw_line = self.rfile.readline(65537)
        if not raw_line:
            return None
        if len(raw_line) > 65536:
            raise ValueError("message too large")
        event = json.loads(raw_line.decode("utf-8"))
        if not isinstance(event, dict):
            raise ValueError("message must be a JSON object")
        return event

    def handle(self):
        try:
            hello = self.read_event()
        except (UnicodeDecodeError, json.JSONDecodeError, ValueError):
            self.send_event({"type": "error", "reason": "invalid message"})
            return
        if hello is None:
            return
        if hello.get("type") != "hello" or not isinstance(hello.get("user"), str):
            self.send_event(
                {"type": "error", "reason": "hello must be the first message"}
            )
            return

        user_id = hello["user"]
        reason = self.state.login(user_id, self)
        if reason:
            self.send_event({"type": "error", "reason": reason})
            return

        self.user_id = user_id
        self.send_event({"type": "accepted"})
        for message in self.state.take_pending(user_id):
            self.send_event(message.event())

        try:
            while True:
                try:
                    event = self.read_event()
                except (UnicodeDecodeError, json.JSONDecodeError, ValueError):
                    self.send_event(
                        {"type": "error", "reason": "invalid message"}
                    )
                    continue
                if event is None or not self.process_event(event):
                    break
        finally:
            self.state.logout(self.user_id, self)

    def process_event(self, event):
        event_type = event.get("type")

        if event_type == "list_peers":
            self.send_event(self.state.roster_event())

        elif event_type == "chat":
            recipient = event.get("to")
            text = event.get("text")
            if not isinstance(recipient, str) or not isinstance(text, str):
                self.send_event({"type": "error", "reason": "malformed chat"})
            else:
                message, reason = self.state.store_message(
                    self.user_id, recipient, text
                )
                if reason:
                    self.send_event({"type": "error", "reason": reason})
                else:
                    self.send_event(
                        {
                            "type": "delivered",
                            "id": message.message_id,
                            "timestamp": message.timestamp,
                        }
                    )

        elif event_type == "fetch_thread":
            other = event.get("with")
            if not isinstance(other, str) or not other:
                self.send_event(
                    {"type": "error", "reason": "malformed thread request"}
                )
            else:
                for message in self.state.conversation(self.user_id, other):
                    self.send_event(message.event())
                self.send_event({"type": "thread_end", "with": other})

        elif event_type == "activity":
            recipient = event.get("to")
            if not isinstance(recipient, str) or not recipient:
                self.send_event(
                    {"type": "error", "reason": "malformed activity"}
                )
            else:
                self.state.send_activity(self.user_id, recipient)

        elif event_type == "close":
            return False

        else:
            self.send_event(
                {
                    "type": "error",
                    "reason": f"unknown event: {event_type or '<missing>'}",
                }
            )

        return True


class ThreadedChatServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

    def __init__(self, address, known_users=None):
        super().__init__(address, ChatRequestHandler)
        self.state = ChatState(known_users)
        self.write_lock = threading.Lock()


def main():
    parser = argparse.ArgumentParser(description="Run the local chat server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5000)
    parser.add_argument(
        "--allow-remote",
        action="store_true",
        help="allow binding to a non-loopback interface (unsafe demo mode)",
    )
    args = parser.parse_args()

    if not args.allow_remote and not is_loopback_host(args.host):
        parser.error("non-loopback binding requires --allow-remote")

    with ThreadedChatServer((args.host, args.port)) as server:
        print(f"Chat server listening on {args.host}:{server.server_address[1]}")
        print("Open two more terminals and run clients as alice and bob.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nStopping server.")


if __name__ == "__main__":
    main()

