# Network architectures and layered communication

## The central idea

A network application works because several layers cooperate while solving
different problems. The application defines the meaning of messages; the
transport layer moves data between processes; the network layer forwards
packets across interconnected networks; and the link layer moves frames over a
local medium.

This separation makes systems easier to evolve. A web application can use the
same HTTP semantics over different access networks, while routers can forward
IP packets without understanding the page, image, or API response inside them.

## Architectures considered

### Client-server

Clients initiate requests to an always-available or highly available server.
The server centralizes identity, storage, coordination, and policy. HTTP, DNS
resolvers, email services, and the runnable chat project all use client-server
ideas, although large services distribute the server role across many
machines.

### Peer-to-peer

Peers can both request and supply resources. This can reduce dependence on a
single central server and use capacity contributed by participants, but it
also complicates discovery, availability, security, and coordination.

### Circuit and packet switching

Circuit switching reserves resources for a communication session and offers
predictable service. Packet switching statistically multiplexes shared links,
usually improving utilization for bursty data but introducing variable delay
and possible loss when demand exceeds capacity.

## Design lesson

Architecture is a trade-off among control, scale, resilience, utilization,
latency, and operational complexity. A technically correct protocol can still
be a poor system choice if the architecture does not match the workload.

For AI systems, the same reasoning applies to communication between data
sources, model-serving endpoints, orchestration services, users, and edge
devices. The model is one participant in a larger networked architecture.

