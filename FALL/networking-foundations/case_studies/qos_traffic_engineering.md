# QoS, traffic engineering, and fair resource allocation

## Why resource allocation matters

Network capacity is shared. When several flows compete for a bottleneck link,
the network must decide how packets wait, which packets are sent first, and
what happens when a queue is full. The result affects throughput, delay,
jitter, packet loss, and fairness.

## Quality of service

Quality of service (QoS) describes mechanisms used to provide different
service characteristics to different traffic classes. The relevant metric
depends on the application:

- interactive voice and video are sensitive to delay and jitter;
- bulk transfers usually value sustained throughput;
- control traffic may require low loss and predictable delivery; and
- web and API traffic often values short response times.

Classification, marking, scheduling, policing, shaping, admission control,
and queue management can influence these characteristics. QoS cannot create
capacity that does not exist; it defines how limited capacity is managed.

## Traffic engineering

Shortest-path routing alone can concentrate traffic on one path while other
links remain underused. Traffic engineering considers demand, capacity, and
policy when selecting or influencing paths. Its purpose may be to avoid hot
spots, improve resilience, satisfy service objectives, or use infrastructure
more efficiently.

## Efficiency and fairness

Maximum total throughput does not automatically mean a fair allocation. A
resource policy should make its fairness objective explicit. Equal throughput,
proportional fairness, and priority-based service produce different outcomes.

TCP congestion control contributes to distributed resource sharing by
adjusting a sender's rate in response to network conditions. This is distinct
from flow control, which prevents a fast sender from overwhelming a particular
receiver's available buffer.

## Practical interpretation

When an application slows down, adding retries may worsen the shared
bottleneck. A sound investigation separates receiver limitations, network
congestion, path selection, and application behaviour before choosing a fix.

