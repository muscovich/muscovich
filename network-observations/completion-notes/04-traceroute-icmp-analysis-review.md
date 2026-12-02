# Traceroute and ICMP Analysis Review

**Level:** Intermediate | **Estimated time:** 30-40 minutes
**Status:** Interpretation guide prepared; two live traces remain pending.

## Objective

Explain how TTL-limited probes elicit ICMP responses and how to compare repeated traces without treating timeouts as proof of failure.

## Safe scope

Run a small number of ordinary probes to a destination you are permitted to contact. Follow network policy. Do not use high-volume probes or attempt to evade filtering.

## Concepts

- IPv4 TTL is decremented by forwarding routers.
- A router may return ICMP Time Exceeded when TTL expires.
- Traceroute increases TTL to reveal successive responding hops.
- RTT is the measured time between sending a probe and receiving its response.
- ICMP filtering, rate limiting, load balancing, and route changes can affect output.
- The responding source address does not reveal the complete physical topology.

## Procedure

1. Record OS, traceroute implementation, destination, and probe method.
2. On Windows use: tracert -d -h 12 -w 1500 example.com
3. On Linux use: traceroute -n -m 12 -w 1 example.com
4. Record each hop and all reported RTT samples.
5. Repeat the same command once after a short pause.
6. Compare responding hops, RTTs, timeouts, and destination reachability.
7. If capturing, use the icmp display filter and inspect Type 11 Code 0 messages for Time Exceeded.
8. Redact responding addresses before publishing.

## Comparison worksheet

| Hop | Trace 1 result | Trace 1 RTT | Trace 2 result | Trace 2 RTT |
|---|---|---|---|---|
| 1-12 | Not collected | | Not collected | |

## Interpretation

A star means the probe did not produce a response within the configured wait period. Possible explanations include filtering, rate limiting, loss, or a router that does not send the expected response. It does not establish that the hop is down. Different traceroute implementations can use different probe types, so their output is not directly interchangeable.

## Questions

1. Why does a router decrement TTL?
2. What does ICMP Time Exceeded report?
3. Why can later hops respond when an intermediate hop shows a timeout?
4. Why can two traces differ without a network fault?
5. Why is RTT not a direct measurement of router processing time?

## Result status

No traces were supplied. No hop addresses, RTT values, or route changes are claimed.

## References

- RFC 792 - Internet Control Message Protocol: https://www.rfc-editor.org/rfc/rfc792
- RFC 1812 - Requirements for IPv4 Routers: https://www.rfc-editor.org/rfc/rfc1812
- Microsoft tracert: https://learn.microsoft.com/windows-server/administration/windows-commands/tracert
- traceroute manual: https://man7.org/linux/man-pages/man8/traceroute.8.html
