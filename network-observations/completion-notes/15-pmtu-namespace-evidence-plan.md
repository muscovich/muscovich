# IPv4 PMTU Namespace Evidence Plan

**Evidence level:** Procedure and desk analysis only. No namespace, route, ICMP, or fragmentation result is included.

## Purpose

Collect controlled path MTU evidence in an isolated Linux namespace and compare interface MTU, DF ping behavior, ICMP feedback, and TCP MSS.

## Safe scope

Use a disposable Linux VM or host you own. Build only a private veth lab. Do not lower MTU on production interfaces and do not send oversized traffic to third parties.

## Procedure

1. Create an isolated namespace and veth pair:
   `sudo ip netns add pmtu-ns`
   `sudo ip link add veth-host type veth peer name veth-ns`
   `sudo ip link set veth-ns netns pmtu-ns`
2. Assign private documentation addresses and bring interfaces up.
3. Record:
   `ip link show veth-host`
   `sudo ip -n pmtu-ns link show veth-ns`
   `sudo ip -n pmtu-ns route`
4. Capture:
   `sudo tcpdump -i veth-host -nn -s 0 -w pmtu-evidence.pcap 'icmp or tcp'`
5. Run controlled DF probes inside the namespace:
   `sudo ip netns exec pmtu-ns ping -4 -M do -c 2 -s 1200 192.0.2.1`
6. Inspect Wireshark:
   - `icmp.type == 3 && icmp.code == 4`
   - `tcp.flags.syn == 1`
   - `tcp.options.mss`
7. Remove the namespace and verify cleanup.

## Evidence limits

A lack of ICMP does not prove PMTUD is healthy. Offload, capture placement, and local stack behavior can change packet visibility.

## References

- RFC 1191 - IPv4 PMTUD: https://www.rfc-editor.org/rfc/rfc1191
- RFC 9293 - TCP: https://www.rfc-editor.org/rfc/rfc9293
- Linux ip-link: https://man7.org/linux/man-pages/man8/ip-link.8.html
- Linux ip-netns: https://man7.org/linux/man-pages/man8/ip-netns.8.html
