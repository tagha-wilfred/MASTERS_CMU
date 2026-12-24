# Popular network applications and protocols

## HTTP and the web

HTTP uses request and response messages to retrieve or modify resources. A
browser commonly performs several requests for one page because HTML can
reference images, stylesheets, scripts, fonts, and icons that are separate
resources. TCP may divide one response across several segments; the receiving
stack reassembles the byte stream before the application interprets it.

The early socket exercise in this course implemented a minimal HTTP server to
make request parsing, status responses, file retrieval, and `404 Not Found`
behaviour concrete. The exercise was intentionally small and not a production
web server.

## DNS

The Domain Name System maps names to information such as IPv4 and IPv6
addresses, mail exchangers, aliases, and authoritative name servers. Recursive
resolvers query on a client's behalf and cache results according to their
time-to-live values. A non-authoritative answer can therefore be valid while
coming from a cache rather than directly from the zone's authoritative server.

DNS also participates in service delivery. A domain can use aliases and
distributed address records to direct users toward a content delivery network,
improving scale, proximity, and resilience.

## Email

Mail exchange (MX) records identify servers that accept email for a domain.
Lower preference values are attempted first. Organizations can delegate mail
handling to specialized providers for filtering, security, and availability.

## Socket applications

Sockets expose transport services to applications. The runnable chat example
uses one persistent TCP connection per client and a JSON-lines protocol created
specifically for this public portfolio. It demonstrates that application
developers must define framing, field encoding, error handling, and event
semantics even when TCP already provides reliable, ordered bytes.

## Common design question

Choosing a popular application protocol is not just choosing a port number.
The design must consider message semantics, naming, caching, connection
lifetime, security, failure recovery, and the workload's latency and
throughput needs.

