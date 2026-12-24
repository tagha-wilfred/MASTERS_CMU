# Networking Foundations: From Packets to Distributed Applications

An outcome-based portfolio from **Fundamentals of Telecommunications and
Computer Networks** at Carnegie Mellon University Africa.

This repository combines a runnable TCP application with concise technical
case studies. Its purpose is to demonstrate not only what I implemented, but
also how I reason about network architecture, performance, resource sharing,
IPv4 addressing, routing, switching, and widely used network applications.

## What is included

### Runnable TCP chat system

The main implementation is a threaded TCP chat client paired with a new local
server and terminal interface. Together they demonstrate:

- application-layer framing over TCP's byte stream;
- asynchronous reception without blocking user interaction;
- synchronized writes from concurrent callers;
- user presence and transient typing events;
- stored conversation history and offline delivery;
- validation of malformed protocol messages; and
- intentional versus unexpected connection shutdown.

The original course project implemented a networking client against a
course-provided GUI and private server. For public release, the networking
concepts were reimplemented with an independently written local server,
terminal interface, and JSON-lines protocol that is intentionally incompatible
with the classroom system. No classroom protocol, server address, credentials,
roster, or instructor-provided GUI code is included.

### Outcome-based case studies

The written material is organized around the course learning outcomes:

1. [Network architectures](case_studies/network_architectures.md)
2. [QoS, traffic engineering, and fair allocation](case_studies/qos_traffic_engineering.md)
3. [Network-performance evaluation](case_studies/network_performance.md)
4. [IPv4 subnetting and VLANs](case_studies/ipv4_subnetting_vlans.md)
5. [Routing and switching](case_studies/routing_switching.md)
6. [Popular network applications](case_studies/network_applications.md)

The [course outcome map](COURSE_OUTCOMES.md) connects each learning outcome to
specific evidence in the repository.

## Quick start

The runnable project uses only the Python standard library and requires
Python 3.8 or newer.

Client and server operation is restricted to loopback addresses by default.
Remote operation requires the explicit `--allow-remote` flag and is not
recommended because this educational demo has no authentication or encryption.

### 1. Start the local server

From the repository root:

```bash
python -m chat_app.mock_server
```

On systems where Python 3 is invoked as `python3`, use `python3` in the same
commands.

### 2. Connect two users

Open two more terminals in the repository root.

```bash
python -m chat_app.cli alice
```

```bash
python -m chat_app.cli bob
```

Try the following commands:

```text
/users
/msg bob Hello from Alice
/typing bob
/history bob
/quit
```

The server also knows an initially offline user named `carol`. Send a message
to Carol, then connect as Carol to observe offline delivery.

### 3. Run the tests

```bash
python -m unittest discover -s tests -v
```

The test suite checks protocol parsing, malformed input, roster conversion,
live message delivery, typing events, history replay, and delivery after an
offline user reconnects.

## Architecture

```text
Terminal UI              Local TCP server              Terminal UI
    |                            |                           |
ChatClient  <--- TCP stream ---> | <--- TCP stream ---> ChatClient
    |                            |                           |
callback events           history and presence          callback events
```

Each client command is a newline-terminated UTF-8 message. Because TCP does
not preserve application message boundaries, the client buffers incoming bytes
until it finds a newline. The receiver runs on a background thread, and a lock
ensures two sends cannot interleave their protocol lines.

See the [architecture and protocol notes](docs/architecture.md) for the design
and its production limitations.

See [Security](SECURITY.md) before changing the loopback-only defaults.

## Repository structure

```text
.
|-- README.md
|-- COURSE_OUTCOMES.md
|-- SECURITY.md
|-- chat_app/
|   |-- chat_client.py
|   |-- mock_server.py
|   `-- cli.py
|-- tests/
|   `-- test_chat.py
|-- docs/
|   `-- architecture.md
`-- case_studies/
    |-- network_architectures.md
    |-- qos_traffic_engineering.md
    |-- network_performance.md
    |-- ipv4_subnetting_vlans.md
    |-- routing_switching.md
    `-- network_applications.md
```

## What I learned

The course changed my view of networking from a collection of protocols into
a system of coordinated trade-offs. Reliability, responsiveness, scalability,
and fairness emerge from decisions made across layers: application framing,
transport behaviour, routing, switching, queueing, naming, and addressing.

This is particularly relevant to my interest in AI. Model-serving APIs, data
pipelines, distributed training, cloud platforms, and edge applications all
depend on network behaviour. A model's execution time is only one component of
the latency, reliability, and cost experienced by its users.

## Scope and academic integrity

This is a curated learning portfolio, not a dump of graded submissions. It
does not include assignment prompts, complete homework solutions, textbooks,
private packet captures, credentials, identifiable class interactions, or code
provided by the teaching team. The case studies are original summaries of the
concepts and experiments I completed during the course.

## License

The code and original written material in this repository are available under
the [MIT License](LICENSE).

