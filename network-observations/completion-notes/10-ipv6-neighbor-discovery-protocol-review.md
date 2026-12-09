# IPv6 Neighbor Discovery Protocol Research Review

**Review type:** Desk-based protocol research  
**Status:** Protocol review completed; live neighbor-cache output and packet evidence not collected.

## Scope

This review develops the existing IPv6 Neighbor Discovery lab into a protocol reference for later evidence collection. It does not claim that any router advertisement, solicitation, or neighbor entry was observed.

## Protocol findings

IPv6 Neighbor Discovery (ND) is carried by ICMPv6 and provides functions that include address resolution, router discovery, prefix discovery, and Neighbor Unreachability Detection. It replaces the role ARP plays for IPv4 address resolution and adds functions that are integrated into IPv6 configuration and reachability behavior.

The principal message types are:

- Router Solicitation (RS), ICMPv6 type 133: a host asks routers to send Router Advertisements.
- Router Advertisement (RA), ICMPv6 type 134: a router advertises information such as router lifetime, prefixes, and configuration flags.
- Neighbor Solicitation (NS), ICMPv6 type 135: a node asks about a target IPv6 address or checks neighbor reachability.
- Neighbor Advertisement (NA), ICMPv6 type 136: a node responds with neighbor information or reachability confirmation.
- Redirect, ICMPv6 type 137: a router informs a host of a better first hop for a destination, subject to the protocol's conditions.

IPv6 uses multicast rather than IPv4 broadcast for these local-link discovery functions. Solicited-node multicast helps target address resolution traffic to a group associated with the target address.

The Linux neighbor table represents cached neighbor information and state. A neighbor entry is not a packet history: an entry can exist without a corresponding solicitation appearing in a short capture. Cache state may have been populated before capture began, and reachability state can change as the kernel probes or receives traffic.

Link-local IPv6 addresses are scoped to a link. When interpreting or using them on a multi-interface host, the interface scope is important; the same link-local address range is used on multiple links.

## Defensive analysis considerations

- Unexpected Router Advertisements should be investigated against the authorised network design.
- An RA can influence default-router and prefix configuration, so source and interface context matter.
- Absence of an RA in a short capture does not prove that no RA exists on the link.
- Do not infer spoofing from a single unfamiliar address without checking approved router inventory and topology.
- Redact stable interface identifiers and local addressing details before publishing captures.

## Evidence still required

A live authorised capture and corresponding ip -6 addr, ip -6 route, and ip -6 neigh output are still required. No interface, prefix, router, neighbor state, or ICMPv6 packet is asserted as observed.

## Follow-up analysis

1. Record the active interface and IPv6 configuration.
2. Capture ICMPv6 on that interface in an authorised lab.
3. Identify RS, RA, NS, and NA messages by type.
4. Compare packet fields with the Linux neighbor table before and after ordinary local-link communication.
5. Note capture start time and whether the neighbor cache was already populated.
6. Redact addresses and identifiers before publication.

## References

- RFC 4861 - Neighbor Discovery for IP version 6: https://www.rfc-editor.org/rfc/rfc4861
- RFC 4862 - IPv6 Stateless Address Autoconfiguration: https://www.rfc-editor.org/rfc/rfc4862
- RFC 4443 - ICMPv6: https://www.rfc-editor.org/rfc/rfc4443
- Linux ip-neighbour manual: https://man7.org/linux/man-pages/man8/ip-neighbour.8.html
- Wireshark ICMPv6 display filter reference: https://www.wireshark.org/docs/dfref/i/icmpv6.html
