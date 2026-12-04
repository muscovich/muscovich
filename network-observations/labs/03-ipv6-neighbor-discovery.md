# IPv6 Neighbor Discovery Analysis

**Level:** Intermediate | **Estimated time:** 35-50 minutes
**Status:** Procedure and protocol analysis prepared; no live neighbour-cache output or packet capture is included.

## Objective

Understand how IPv6 Neighbor Discovery (ND) performs address resolution and router discovery, and distinguish it from IPv4 ARP.

## Safe scope

Use only your own Linux host or an authorised lab VM and its local link. Use read-only inspection and ordinary connectivity checks. Do not send forged advertisements, alter routes, or interfere with other devices.

## Concepts

- IPv6 Neighbor Discovery is carried by ICMPv6.
- Neighbor Solicitation (NS) and Neighbor Advertisement (NA) support address resolution and reachability checks.
- Router Solicitation (RS) and Router Advertisement (RA) support default-router discovery and network configuration.
- Neighbor Unreachability Detection helps determine whether a neighbor remains reachable.
- IPv6 uses multicast rather than IPv4-style broadcast for these functions.
- The hop limit and ICMPv6 message type/code are useful packet-analysis fields.

## Required tools

- Linux with IPv6 enabled
- `ip` from iproute2
- Wireshark or tcpdump
- Optional: `ping -6`

## Procedure

1. Record `ip -6 addr show` and `ip -6 route show`.
2. Inspect the current cache with `ip -6 neigh show`.
3. Start a capture on the active interface using `icmp6` as the capture filter.
4. Perform one ordinary ping to the local IPv6 default gateway if one is configured and authorised for testing.
5. Stop the capture and inspect ICMPv6 packets.
6. Apply Wireshark filters:
   - `icmpv6.type == 135` for Neighbor Solicitation
   - `icmpv6.type == 136` for Neighbor Advertisement
   - `icmpv6.type == 133` for Router Solicitation
   - `icmpv6.type == 134` for Router Advertisement
7. Compare the observed messages with the neighbour-cache state. A cached entry may mean no new solicitation is visible.
8. Redact link-local addresses and interface identifiers before publishing.

## Observation worksheet

| Item | Observation |
|---|---|
| Interface and IPv6 prefix | Not collected |
| Default IPv6 route | Not collected |
| Initial neighbor state | Not collected |
| NS/NA observed | Not collected |
| RS/RA observed | Not collected |
| Neighbor state after test | Not collected |

## Interpretation notes

An NS asks about a target IPv6 address; an NA communicates the corresponding link-layer information or reachability response. An RA can advertise prefixes, router lifetime, and configuration flags. The absence of an RA in a short capture does not prove that router advertisements are disabled: the capture may have started after the periodic or solicited advertisement.

## Questions

1. Why does IPv6 ND use multicast instead of broadcast?
2. What is the difference between NS/NA and RS/RA?
3. Why can a neighbor entry exist without a new NS in the capture?
4. What information can an RA provide?
5. Why should an IPv6 link-local address be interpreted together with its interface scope?

## Expected learning outcomes

You should be able to identify core ND messages, explain the relationship between packet exchanges and the Linux neighbor cache, and distinguish IPv6 ND from IPv4 ARP.

## Result status

No IPv6 command output or packet capture was supplied. No neighbor state or router advertisement is claimed as observed.

## References

- RFC 4861 - Neighbor Discovery for IP version 6: https://www.rfc-editor.org/rfc/rfc4861
- RFC 4862 - IPv6 Stateless Address Autoconfiguration: https://www.rfc-editor.org/rfc/rfc4862
- Linux ip-neighbour manual: https://man7.org/linux/man-pages/man8/ip-neighbour.8.html
- Wireshark ICMPv6 display filter reference: https://www.wireshark.org/docs/dfref/i/icmpv6.html
