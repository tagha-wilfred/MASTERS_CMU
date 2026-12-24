# Chat system architecture

The runnable project preserves the central design lesson from the course:
applications must create their own message boundaries on top of TCP's ordered
byte stream.

```mermaid
sequenceDiagram
    participant A as Alice CLI
    participant AC as Alice ChatClient
    participant S as Local server
    participant BC as Bob ChatClient
    participant B as Bob CLI

    A->>AC: send_message("bob", text)
    AC->>S: {type: chat, to: bob, text: hello}\n
    S-->>AC: {type: delivered, id: 1, ...}\n
    S-->>BC: {type: message, from: alice, ...}\n
    BC-->>B: on_message(...)
```

## Responsibilities

### `ChatClient`

- Maintains one long-lived TCP connection.
- frames commands as newline-terminated UTF-8 JSON objects;
- buffers partial reads until a complete line is available;
- preserves free text without delimiter ambiguity;
- receives asynchronous events on a background thread;
- serializes writes with a lock; and
- distinguishes an intentional shutdown from an unexpected disconnect.

### Terminal interface

The terminal interface implements the callback contract expected by the
client. It prints events received by the background thread while the main
thread remains available for user input. It replaces the course-provided GUI,
which is intentionally not included in this repository.

### Local server

The local server was added for this portfolio. It supports concurrent users,
online status, private messages, typing notifications, and in-memory history.
It provides a reproducible environment without relying on private course
infrastructure.

## Protocol design

Each protocol message is one UTF-8 JSON object followed by a newline. The
`type` property identifies the event, and named properties carry its data.
This portfolio protocol was created for the public demonstration and is
intentionally incompatible with the classroom system.

| Direction | Example | Purpose |
|---|---|---|
| Client to server | `{"type":"hello","user":"alice"}` | Establish a local demo identity. |
| Client to server | `{"type":"chat","to":"bob","text":"hello"}` | Store and deliver a message. |
| Client to server | `{"type":"list_peers"}` | Request presence information. |
| Client to server | `{"type":"fetch_thread","with":"bob"}` | Replay a conversation. |
| Server to client | `{"type":"delivered","id":1,...}` | Confirm storage by the server. |
| Server to client | `{"type":"message","id":1,...}` | Deliver or replay text. |
| Server to client | `{"type":"activity","from":"alice"}` | Report transient activity. |

This is deliberately a learning protocol rather than a production chat
protocol. It is restricted to loopback by default. A production design would
still require encryption, authenticated identities, persistent storage, rate
limiting, and stronger authorization.

