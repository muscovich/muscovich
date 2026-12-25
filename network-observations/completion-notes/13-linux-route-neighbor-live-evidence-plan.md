# Linux Route and Neighbor Live Evidence Plan

**Evidence level:** Procedure, desk analysis, and synthetic helper validation only. No live route, neighbor, or ARP result is included.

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

## Privacy-conscious JSON summary

The repository now includes `tools/neigh_summary.py`, a local-only summariser for saved `ip -j neigh` output:

```bash
ip -j neigh > neighbors.json
python tools/neigh_summary.py neighbors.json
```

The script does not execute `ip` or query the host. It reads only the supplied JSON file and reports aggregate address-family, neighbor-state, and router-flag counts. It deliberately omits destination addresses, link-layer addresses, interface names, and raw entries. Treat the original JSON as sensitive and keep it local.

Seven automated tests and a CLI run against hand-authored synthetic JSON passed in an isolated Linux container with Python 3.13.5. The tests include privacy assertions; the CLI fixture uses documentation-range addresses. No live neighbor cache or packet capture was accessed. See `tools/neigh-summary-validation.md`.

The aggregate output is not a packet history or proof of reachability. Compare it with a timestamped route lookup and authorised ARP/ICMPv6 capture before drawing conclusions. The next evidence step remains an actual read-only snapshot from an authorised host, with identifiers redacted before publication.

## Defensive interpretation

Unexpected gateway changes, unsolicited ARP replies, or inconsistent route selection should be treated as investigation leads, not conclusions. Validate against approved topology and device inventory.

## References

- Linux ip-route: https://man7.org/linux/man-pages/man8/ip-route.8.html
- Linux ip-neighbour: https://man7.org/linux/man-pages/man8/ip-neighbour.8.html
- RFC 826 - ARP: https://www.rfc-editor.org/rfc/rfc826
- RFC 792 - ICMP: https://www.rfc-editor.org/rfc/rfc792
- RFC 4861 - IPv6 Neighbor Discovery: https://www.rfc-editor.org/rfc/rfc4861
- Wireshark ARP filter reference: https://www.wireshark.org/docs/dfref/a/arp.html
