# Evaluating network performance

## Measurement questions

Performance is not one number. An evaluation should begin with the application's
need and select measurements that reflect it:

| Metric | What it helps explain |
|---|---|
| Round-trip time | Interactive responsiveness and path delay. |
| Throughput | The useful delivery rate achieved by an application or flow. |
| Packet loss | Congestion, errors, filtering, or overloaded endpoints. |
| Jitter | Variation in delay, especially relevant to real-time traffic. |
| Hop count and path | The sequence of Layer 3 devices observed toward a destination. |

## Traceroute as an investigation tool

Traceroute sends probes with increasing IP time-to-live values. Routers that
decrement the value to zero may return an ICMP response, allowing the tool to
build a hop-by-hop view of a path. Repeated probes also provide round-trip-time
samples for each responding hop.

In the course investigation, traceroute made geographic and organizational
transitions visible through changes in router identity and latency. A large
increase between adjacent displayed hops can suggest a long-distance link or
a change in network, but it does not prove the physical route.

## Limits of interpretation

Traceroute is evidence, not a complete map:

- routers may rate-limit or ignore probe responses;
- forward and return traffic can take different paths;
- load balancing can show several addresses at one hop;
- geolocation databases can be wrong or describe registration rather than
  physical location; and
- a hop's response time includes control-plane behaviour, not only link delay.

Good analysis therefore combines multiple runs, packet captures, addressing
information, and knowledge of protocol behaviour. It reports uncertainty
instead of treating every displayed address as a precise physical waypoint.

## AI-system connection

For a model-serving API, end-to-end response time includes DNS lookup,
connection establishment, network transit, queueing, application processing,
and inference. Network measurements help separate transport and infrastructure
effects from model execution time.

