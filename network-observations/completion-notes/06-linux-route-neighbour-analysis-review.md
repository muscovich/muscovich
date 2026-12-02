# Linux Route and Neighbour Analysis Review

**Level:** Intermediate | **Estimated time:** 30-40 minutes
**Status:** Analysis guide prepared; live Linux command output remains pending.

## Objective

Explain how Linux selects a route and how the neighbour table resolves the link-layer next hop for IPv4 and IPv6.

## Safe scope

Use a Linux system or VM you own or are authorised to inspect. Use read-only commands. Do not flush neighbour entries, change routes, poison ARP, or scan other devices.

## Procedure

1. Record uname -a and ip -br addr.
2. Inspect routes with ip -4 route show and ip -6 route show.
3. Ask the kernel for a route decision using ip route get 1.1.1.1, or a permitted local destination.
4. Inspect ip neigh show and ip -6 neigh show.
5. If authorised, send one ordinary ping to the configured gateway.
6. Recheck the neighbour table and compare the state.
7. If capturing, use arp, icmp, and icmpv6 display filters.
8. Record whether an ARP exchange was actually visible; a cached mapping may mean no new ARP packet appears.

## Concepts

The routing table selects an outgoing interface and next hop. ARP resolves an IPv4 address on the local link to a link-layer address. For an off-link destination, the Ethernet frame is normally addressed to the local gateway while the IP packet retains the remote destination IP. IPv6 uses Neighbor Discovery over ICMPv6 rather than ARP.

Neighbour states such as REACHABLE, STALE, DELAY, PROBE, and INCOMPLETE describe kernel resolution and reachability state. A STALE entry is not automatically an error.

## Observation table

| Item | Actual result |
|---|---|
| Linux distribution | Not collected |
| Interface and address | Not collected |
| Default route | Not collected |
| Route lookup | Not collected |
| Neighbour states | Not collected |
| ARP/NDP packet evidence | Not collected |

## Questions

1. What is longest-prefix route selection?
2. Why does an off-link IPv4 destination usually cause ARP for the gateway?
3. What is the difference between a route and a neighbour entry?
4. Why can a successful connection occur without a new ARP packet in the capture?
5. What does STALE mean and why is it not proof of a fault?

## Result status

No Linux command output or PCAP was supplied. The actual interface, routes, neighbour entries, and packet observations remain uncollected.

## References

- ip-route manual: https://man7.org/linux/man-pages/man8/ip-route.8.html
- ip-neighbour manual: https://man7.org/linux/man-pages/man8/ip-neighbour.8.html
- RFC 826 - ARP: https://www.rfc-editor.org/rfc/rfc826
- RFC 4861 - IPv6 Neighbor Discovery: https://www.rfc-editor.org/rfc/rfc4861
