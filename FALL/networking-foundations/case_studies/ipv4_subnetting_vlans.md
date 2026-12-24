# IPv4 subnetting and VLAN design

## Scenario

Consider an organization with one `172.17.0.0/16` allocation and three
departments with different host requirements. Variable Length Subnet Masking
(VLSM) assigns the largest network first and uses a prefix appropriate to each
department.

| Department | Required hosts | Prefix | Usable addresses | Example allocation |
|---|---:|---:|---:|---|
| Finance | 100 | `/25` | 126 | `172.17.0.0/25` |
| Procurement | 60 | `/26` | 62 | `172.17.0.128/26` |
| IT | 30 | `/27` | 30 | `172.17.0.192/27` |

The allocations do not overlap, and addresses from `172.17.0.224` onward
remain available. The IT allocation meets the stated requirement exactly but
has no spare host capacity, so expected growth could justify assigning it a
larger subnet.

## Why VLSM helps

Using the same large subnet size for every department wastes IPv4 addresses.
Using the smallest viable prefix for each requirement conserves address space,
which matters because IPv4 has a limited 32-bit address space. Subnetting does
not solve global exhaustion by itself, but it supports more deliberate local
allocation alongside mechanisms such as private addressing, NAT, and the
long-term transition to IPv6.

## VLAN implementation

Finance, Procurement, and IT can be assigned VLANs 10, 20, and 30. Access
ports place endpoint frames into one VLAN, while trunk links carry frames from
multiple VLANs between switches using VLAN tags.

Devices in the same VLAN and IP subnet can communicate across correctly
configured trunks. Devices in different VLANs cannot communicate through
Layer 2 switching alone; they need a router or Layer 3 switch with an interface
and gateway in each subnet.

## Operational lessons

- Calculate network, broadcast, and usable ranges before assigning hosts.
- Allocate with both current demand and credible growth in mind.
- Verify access-port membership and allowed VLANs on every trunk.
- Treat VLAN separation as one control, not as a complete security strategy.
- Use spanning-tree mechanisms when redundant Layer 2 paths could create loops.

