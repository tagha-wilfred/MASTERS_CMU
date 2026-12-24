import threading
import time
import unittest

from chat_app.chat_client import ChatClient
from chat_app.mock_server import ThreadedChatServer


class RecordingHandler:
    def __init__(self):
        self.messages = []
        self.acks = []
        self.users = []
        self.typing = []
        self.history_ends = []
        self.errors = []
        self.disconnected = threading.Event()
        self.changed = threading.Condition()

    def _record(self, collection, value):
        with self.changed:
            collection.append(value)
            self.changed.notify_all()

    def on_message(self, msg_id, sender, recipient, timestamp, text):
        self._record(
            self.messages, (msg_id, sender, recipient, timestamp, text)
        )

    def on_ack(self, msg_id, timestamp):
        self._record(self.acks, (msg_id, timestamp))

    def on_users(self, users):
        self._record(self.users, users)

    def on_typing(self, sender):
        self._record(self.typing, sender)

    def on_history_end(self, other_id):
        self._record(self.history_ends, other_id)

    def on_error(self, reason):
        self._record(self.errors, reason)

    def on_disconnect(self):
        self.disconnected.set()

    def wait_for(self, predicate, timeout=2):
        deadline = time.monotonic() + timeout
        with self.changed:
            while not predicate():
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    return False
                self.changed.wait(remaining)
        return True


class DispatchTests(unittest.TestCase):
    def setUp(self):
        self.handler = RecordingHandler()
        self.client = ChatClient(self.handler)

    def test_message_text_preserves_pipe_characters(self):
        self.client._dispatch(
            {
                "type": "message",
                "id": 42,
                "from": "alice",
                "to": "bob",
                "timestamp": "2026-01-01 12:00:00 UTC",
                "text": "hello|network",
            }
        )
        self.assertEqual(self.handler.messages[0][4], "hello|network")

    def test_malformed_message_reports_error(self):
        self.client._dispatch(
            {"type": "delivered", "id": "not-an-integer", "timestamp": "now"}
        )
        self.assertEqual(
            self.handler.errors, ["malformed server message: delivered"]
        )

    def test_roster_status_becomes_boolean(self):
        self.client._dispatch(
            {
                "type": "peers",
                "users": [
                    {"user": "alice", "online": True},
                    {"user": "bob", "online": False},
                ],
            }
        )
        self.assertEqual(
            self.handler.users[0], [("alice", True), ("bob", False)]
        )

    def test_remote_connection_requires_explicit_opt_in(self):
        with self.assertRaisesRegex(ConnectionError, "remote connections"):
            self.client.connect("192.0.2.1", 5000, "alice")


class IntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadedChatServer(("127.0.0.1", 0))
        cls.thread = threading.Thread(
            target=cls.server.serve_forever, daemon=True
        )
        cls.thread.start()
        cls.host, cls.port = cls.server.server_address

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def setUp(self):
        self.alice_handler = RecordingHandler()
        self.bob_handler = RecordingHandler()
        self.alice = ChatClient(self.alice_handler)
        self.bob = ChatClient(self.bob_handler)
        self.alice.connect(self.host, self.port, "alice")
        self.bob.connect(self.host, self.port, "bob")

    def tearDown(self):
        self.alice.disconnect()
        self.bob.disconnect()

    def test_roster_message_typing_and_history(self):
        self.alice.request_users()
        self.assertTrue(
            self.alice_handler.wait_for(lambda: bool(self.alice_handler.users))
        )
        roster = dict(self.alice_handler.users[-1])
        self.assertTrue(roster["alice"])
        self.assertTrue(roster["bob"])

        self.alice.send_typing("bob")
        self.assertTrue(
            self.bob_handler.wait_for(lambda: "alice" in self.bob_handler.typing)
        )

        self.alice.send_message("bob", "hello|from TCP")
        self.assertTrue(
            self.alice_handler.wait_for(lambda: bool(self.alice_handler.acks))
        )
        self.assertTrue(
            self.bob_handler.wait_for(lambda: bool(self.bob_handler.messages))
        )
        self.assertEqual(self.bob_handler.messages[-1][4], "hello|from TCP")

        self.bob.request_history("alice")
        self.assertTrue(
            self.bob_handler.wait_for(
                lambda: "alice" in self.bob_handler.history_ends
            )
        )
        self.assertGreaterEqual(len(self.bob_handler.messages), 2)
        self.assertEqual(self.bob_handler.errors, [])

    def test_message_is_delivered_after_offline_user_connects(self):
        self.alice.send_message("carol", "queued while offline")
        self.assertTrue(
            self.alice_handler.wait_for(lambda: bool(self.alice_handler.acks))
        )

        carol_handler = RecordingHandler()
        carol = ChatClient(carol_handler)
        try:
            carol.connect(self.host, self.port, "carol")
            self.assertTrue(
                carol_handler.wait_for(lambda: bool(carol_handler.messages))
            )
            self.assertEqual(
                carol_handler.messages[-1][4], "queued while offline"
            )
        finally:
            carol.disconnect()


if __name__ == "__main__":
    unittest.main()

