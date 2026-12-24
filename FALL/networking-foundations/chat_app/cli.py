"""Small terminal interface for the portfolio chat client."""

import argparse
import threading

from .chat_client import ChatClient


class TerminalHandler:
    """Print asynchronous client events without depending on a GUI toolkit."""

    def __init__(self):
        self.disconnected = threading.Event()

    def on_message(self, msg_id, sender, recipient, timestamp, text):
        print(f"\n[{timestamp}] {sender} -> {recipient}: {text} (#{msg_id})")

    def on_ack(self, msg_id, timestamp):
        print(f"\n[delivered {timestamp}] message #{msg_id}")

    def on_users(self, users):
        summary = ", ".join(
            f"{user_id} ({'online' if online else 'offline'})"
            for user_id, online in users
        )
        print(f"\nUsers: {summary}")

    def on_typing(self, sender):
        print(f"\n{sender} is typing...")

    def on_history_end(self, other_id):
        print(f"\nEnd of history with {other_id}.")

    def on_error(self, reason):
        print(f"\nServer error: {reason}")

    def on_disconnect(self):
        print("\nConnection closed unexpectedly.")
        self.disconnected.set()


HELP = """Commands:
  /users                  list users and online status
  /msg USER TEXT          send a private message
  /history USER           replay a conversation
  /typing USER            send a transient typing event
  /quit                    disconnect
  /help                    show this help
"""


def main():
    parser = argparse.ArgumentParser(description="Run a terminal chat client")
    parser.add_argument("user_id", help="local demo identity, such as alice")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5000)
    parser.add_argument(
        "--allow-remote",
        action="store_true",
        help="allow connecting to a non-loopback host (unsafe demo mode)",
    )
    args = parser.parse_args()

    handler = TerminalHandler()
    client = ChatClient(handler)
    client.connect(
        args.host,
        args.port,
        args.user_id,
        allow_remote=args.allow_remote,
    )
    print(f"Connected as {args.user_id}. Type /help for commands.")
    client.request_users()

    try:
        while not handler.disconnected.is_set():
            try:
                line = input("> ").strip()
            except EOFError:
                break

            if not line:
                continue
            if line == "/quit":
                break
            if line == "/help":
                print(HELP)
            elif line == "/users":
                client.request_users()
            elif line.startswith("/msg "):
                parts = line.split(" ", 2)
                if len(parts) != 3:
                    print("Usage: /msg USER TEXT")
                else:
                    client.send_message(parts[1], parts[2])
            elif line.startswith("/history "):
                client.request_history(line.split(" ", 1)[1])
            elif line.startswith("/typing "):
                client.send_typing(line.split(" ", 1)[1])
            else:
                print("Unknown command. Type /help.")
    finally:
        client.disconnect()


if __name__ == "__main__":
    main()

