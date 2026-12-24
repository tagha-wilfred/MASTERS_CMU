# Routing, forwarding, and switching

## Forwarding versus routing

Forwarding is the local action of moving an arriving packet to an output
interface. Routing is the broader process that determines which paths and
forwarding-table entries should exist.

Routers compare a destination address with stored prefixes and use the
longest matching prefix. A more specific route therefore overrides a less
specific route, while a default route provides a fallback when no more
specific entry exists.

## Shortest paths

Link-state routing can model a network as a weighted graph. Dijkstra's
algorithm starts at a source, repeatedly finalizes the closest unvisited node,
and relaxes its neighbors. The resulting predecessor relationships form a
shortest-path tree used to derive routes.

The result depends on the metric. If weights represent administrative cost
rather than geographic distance or measured delay, the mathematical shortest
path is not necessarily the physically shortest or fastest path.

## Ethernet switching

A switch learns source MAC addresses from arriving frames and associates them
with ingress ports. It forwards a known unicast toward the learned port and
floods certain unknown or broadcast traffic within the VLAN. VLANs create
separate Layer 2 broadcast domains on shared switching infrastructure.

Redundant Ethernet links improve resilience but can create loops, broadcast
storms, duplicate frames, and unstable MAC tables. Spanning Tree Protocol
selects a loop-free logical topology, while Rapid Spanning Tree improves
convergence after a topology change.

## End-to-end lesson

Switching and routing solve related but distinct problems. A trunk can carry
several VLANs between switches, but it does not route between their IP
subnets. Inter-VLAN communication requires a Layer 3 forwarding decision and
an appropriate default gateway.

