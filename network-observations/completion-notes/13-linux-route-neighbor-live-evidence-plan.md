# Linux Route and Neighbor Live Evidence Plan

**Evidence level:** Procedure and desk analysis only. No live route, neighbor, or ARP result is included.

## Purpose

Turn the existing Linux routing and ARP analysis into a repeatable evidence workflow that correlates route selection, neighbor-cache state, and packet capture.

## Safe scope

Use only a Linux host or lab VM you own or are authorized to administer. Use ordinary connectivity to a permitted local gateway or private lab endpoint. Do not flush shared neighbor tables or alter production routes.

## Procedure

1. Record:
   `ip -br addr`
   `ip route show`
   `ip neigh show`
2. Select an authorised destination and inspect route choice:
   `ip route get <destination>`
3. Start a capture on the selected interface:
   `sudo tcpdump -i <interface> -nn -e -s 0 -w route-neighbor.pcap 'arp or icmp or icmp6'`
4. Perform one ordinary ping to the authorised destination.
5. Stop the capture and inspect:
   - `arp`
   - `icmp`
   - `icmpv6`
6. Compare packet source/destination fields with the route decision and neighbor entry.
7. Record whether the neighbor entry was already present before capture. A missing ARP request does not prove that ARP was unused.

## Defensive interpretation

Unexpected gateway changes, unsolicited ARP replies, or inconsistent route selection should be treated as investigation leads, not conclusions. Validate against approved topology and device inventory.

## References

- Linux ip-route: https://man7.org/linux/man-pages/man8/ip-route.8.html
- Linux ip-neighbour: https://man7.org/linux/man-pages/man8/ip-neighbour.8.html
- RFC 826 - ARP: https://www.rfc-editor.org/rfc/rfc826
- RFC 792 - ICMP: https://www.rfc-editor.org/rfc/rfc792
- Wireshark ARP filter reference: https://www.wireshark.org/docs/dfref/a/arp.html
