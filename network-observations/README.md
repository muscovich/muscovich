# NETWORK OBSERVATIONS

A practical notebook for understanding network traffic, protocols, and the behaviour of connected systems.

This project focuses on controlled experiments, packet-level inspection, and reproducible notes. All testing must be performed on systems you own or are explicitly authorised to assess.

## Contents

- [TCP/IP model](notes/tcp-ip-model.md)
- [DNS investigation](notes/dns-investigation.md)
- [DNS resolution mini lab - 20 minutes](dns-resolution-mini-lab.md)
- [DNS cache behaviour and TTL expiration](dns-cache-and-ttl.md)
- [DNS over TCP and message framing](dns-over-tcp-framing.md)
- [Packet capture basics](labs/packet-capture.md)
- [Lab 002 - TCP connection lifecycle and packet analysis](week-01-tcp-handshake-analysis.md)
- [TCP retransmission and acknowledgement analysis](tcp-retransmission-analysis.md)
- [HTTP request and response inspection on loopback](http-loopback-inspection.md)
- [Traceroute and ICMP path analysis](traceroute-icmp-path-analysis.md)
- [TLS handshake and certificate inspection](tls-handshake-certificate-inspection.md)
- [Verified TLS loopback probe](tools/tls-loopback-probe.md)
- [TLS loopback probe validation](tools/tls-loopback-probe-validation.md)
- [TLS 1.3 packet-evidence visibility boundaries](tls13-packet-evidence-boundaries.md)
- [Linux routing and ARP neighbor analysis](linux-routing-arp-neighbour-analysis.md)
- [Linux host firewall inspection with nftables](nftables-host-firewall-inspection.md)
- [Linux socket and firewall correlation lab](labs/linux-socket-firewall-correlation.md)
- [Lab 05 - TCP and UDP transport comparison](labs/05-tcp-udp-transport-comparison.md)
- [Lab 06 - Linux network namespace isolation](labs/06-linux-network-namespace-isolation.md)
- [Lab 07 - IPv4 path MTU discovery and fragmentation](labs/07-ipv4-path-mtu-discovery.md)
- [Lab 07 - IPv4 PMTU desk analysis](labs/07-ipv4-path-mtu-discovery-analysis.md)
- [PCAP summary tool](tools/pcap-summary/README.md)
- [PCAP summary parser validation notes](tools/pcap-summary/validation-notes.md)
- [PCAP summary parser regression tests](tools/pcap-summary/test_pcap_summary.py)
- [PCAP detail summary extension validation](tools/pcap-summary/details-validation-notes.md)
- [PCAP detail summary regression tests](tools/pcap-summary/test_pcap_summary_details.py)
- [PMTU packet summary helper](tools/pmtu-summary.py)
- [Linux conntrack state and evidence review](completion-notes/18-linux-conntrack-state-review.md)
- [DHCP DORA protocol review](completion-notes/09-dhcp-dora-protocol-review.md)
- [DHCPv6 exchange protocol review](completion-notes/19-dhcpv6-exchange-protocol-review.md)

## Tools and technical references

- [TShark field extraction](tools/tshark-field-extraction.md)
- [tcpdump capture workflows](tools/tcpdump-capture-workflows.md)
- [Wireshark display filter reference](tools/wireshark-display-filter-reference.md)
- [Zeek connection log analysis](tools/zeek-connection-log-analysis.md)
- [Suricata EVE JSON analysis](tools/suricata-eve-json-analysis.md)
- [Zeek and Suricata JSON summary helper](tools/telemetry-json-summary.md)
- [Synthetic telemetry summary validation](tools/telemetry-summary-validation.md)
- [Read-only conntrack sysctl summary helper](tools/conntrack-sysctl-summary.md)
- [Synthetic conntrack sysctl validation](tools/conntrack-sysctl-summary-validation.md)
- [Privacy-conscious neighbor cache summary helper](tools/neigh-summary.md)
- [Synthetic neighbor cache summary validation](tools/neigh-summary-validation.md)
- [DHCPv4 DORA sequence summary helper](tools/dhcp-dora-summary.md)
- [Synthetic DHCP DORA helper validation](tools/dhcp-dora-summary-validation.md)
- [DHCPv6 exchange summary helper](tools/dhcpv6-exchange-summary.md)
- [Synthetic DHCPv6 exchange summary validation](tools/dhcpv6-exchange-summary-validation.md)
- [Linux socket diagnostics](tools/linux-socket-diagnostics-reference.md)
- [Privacy-conscious socket inventory helper](tools/socket-inventory.py)
- [Python TCP loopback observer](tools/python-loopback-socket-observer.py)

## Working method

Each investigation records its objective, scope, environment, method, observations, limitations, and references. Packet captures must be reviewed for credentials, personal data, and other sensitive information before publication.

The lab documents are procedures until the experiment is actually run. Results, command output, and conclusions are added only after collecting evidence. Expected observations are not presented as completed findings.

## Planned work

- Collect redacted packet-level evidence for the TCP connection lifecycle lab; its desk-based analysis is complete.
- Analyse an authorised capture for actual TCP retransmission and acknowledgement evidence; the desk-based analysis is complete.
- Collect actual local HTTP request/response and packet observations; desk-based protocol analysis is complete.
- Run traceroute twice and compare actual hop responses and RTTs; desk-based probe and interpretation analysis is complete.
- Inspect a TLS handshake and certificate verification result using a normal client connection.
- Inspect Linux routes, neighbor-cache state, and ARP resolution on an authorised local system.
- Perform live TLS handshake and certificate verification, recording actual negotiated parameters and packet observations.
- Extend the verified loopback TLS exercise with an authorised packet capture and compare visible handshake fields with the client/server socket results; the TLS 1.3 encrypted-handshake visibility limits are documented.
- Perform live Linux route and neighbor-cache inspection, recording redacted command output and any observed ARP packets.
- Review nftables chains and rules using read-only commands, then correlate them with local listening sockets.
- Run the IPv4 PMTU lab and record actual ICMP and fragment evidence from the isolated namespace path.
- Compare the extended PCAP summary output with Wireshark or TShark on the same authorised synthetic capture.
- Run the Zeek and Suricata JSON summary helper against the same authorised offline capture and compare aggregate outputs with TShark.
- Run the conntrack sysctl summary helper on an authorised Linux host and record a redacted snapshot with kernel/namespace context.
- Run the neighbor-cache summary helper against an authorised Linux `ip -j neigh` snapshot and compare the redacted aggregate with route and ICMPv6/ARP observations.
- Run the DHCP DORA helper against an authorised offline capture and compare its sequence classifications with packet-level review; distinguish initial DORA from renewal/rebinding traffic.
- Run the DHCPv6 exchange summary helper against an authorised offline capture and compare standard, Rapid Commit, Renew, and Rebind classifications with packet-level review.

## Status

Initial protocol notes, DNS investigation notes, DNS resolution and cache procedures, DNS-over-TCP framing, packet-capture basics, TCP connection lifecycle and retransmission exercises, local HTTP inspection with desk-based analysis, traceroute/ICMP with extended desk-based analysis, and TLS handshake/certificate inspection procedures, Linux routing/ARP and nftables firewall inspection procedures, and small PCAP parsing utilities with controlled synthetic-fixture validation notes.

The TLS handshake/certificate and Linux routing/ARP exercises have been reviewed and completed at the desk-based analysis level, with answers and evidence limitations documented. They do not claim live experiments were performed: user-device command output, packet captures, negotiated TLS parameters, certificate details, hop addresses, and RTT measurements remain uncollected. The TCP lifecycle and retransmission procedures still require real packet captures before packet numbers, timestamps, sequence/acknowledgement values, or retransmission findings can be recorded. The HTTP loopback procedure requires a local run and capture before actual response headers, body lengths, and packet segmentation can be recorded. The traceroute procedure requires two local traces before actual hop and RTT comparisons can be reported. The parser validation uses synthetic fixtures and does not represent a live capture or validation on the user's computer.

The IPv4 PMTU procedure now has a separate standards-based desk analysis with answers and a claim-to-evidence matrix. The isolated namespace experiment, ping results, ICMP fields, and fragment observations remain uncollected.

The PCAP summary parser now has eight automated regression tests covering protocol classification, byte order, timestamp magic variants, IPv4 options, truncated Ethernet, unsupported link types, truncated records, and invalid magic. These tests use synthetic fixtures in an isolated analysis environment. They do not represent a live capture or execution on the user's computer. Protocol/endpoint statistics and comparison with Wireshark or TShark remain planned work.

The tools and technical references section adds operational guidance for TShark, tcpdump, Wireshark, Zeek, Suricata, Linux socket inspection, and a Python loopback TCP example. The Python example was exercised in an isolated execution environment using only 127.0.0.1; this does not represent a test on the user's computer.

The PCAP detail-summary extension adds IP-version totals, pseudonymized IPv4 endpoint and directional-pair counts, and TCP SYN/FIN/RST counts. Its five new regression tests and the eight existing parser tests passed against synthetic fixtures in an isolated Linux analysis environment. No live capture or user-device test is claimed.

The new Zeek/Suricata telemetry summary helper reads JSONL locally and reports aggregate protocol, connection-state, service, event-type, and alert severity/category counts without emitting connection identifiers or packet content. Five tests passed and the CLI was exercised with hand-authored synthetic JSONL fixtures in an isolated Linux container. This is not a sensor run or evidence from a live network. Individual record correlation and TShark comparison remain unperformed.

The Linux conntrack state review documents Netfilter's state classifications, distinguishes conntrack metadata from TCP socket states, and adds a read-only evidence worksheet. It is desk-based research only; no local firewall, socket, conntrack, or packet evidence was collected.

The conntrack sysctl summary helper reads only five allowlisted kernel sysctl files, reports count/max capacity ratio when valid, and omits flow identifiers and endpoint data. Five tests passed against temporary synthetic files in an isolated Linux container. No real host sysctl snapshot or conntrack table was read; host-specific inspection remains planned.

The neighbor-cache summary helper processes saved `ip -j neigh` JSON and reports only aggregate address-family, state, and router-flag counts. Seven tests and a CLI exercise passed against synthetic fixtures in an isolated Linux container. No real neighbor table, route, ARP/NDP packet, or user device was inspected.

The DHCPv4 DORA helper groups normalised event records in memory by transaction ID and client hardware address, then reports aggregate message counts and ordered DISCOVER/OFFER/REQUEST/ACK classifications without emitting those identifiers. Seven tests and a CLI exercise passed against hand-authored synthetic JSON in an isolated container. It is a sequence heuristic, not a complete DHCP state machine. No PCAP, DHCP client/server, lease, or live network evidence was accessed; offline capture analysis remains planned.

The DHCPv6 exchange review is based on RFC 9915 (January 2026) and the current IANA DHCPv6 message-type registry. A new normalised-event helper distinguishes the standard four-message Solicit/Advertise/Request/Reply pattern, Rapid Commit Solicit/Reply, and selected maintenance exchanges. Seven tests, Python compilation, and a CLI exercise passed using synthetic fixtures in an isolated Python 3.13.5 Linux container. The helper groups records using an analyst-supplied opaque capture-local exchange key rather than treating the short transaction ID as globally unique. No DHCPv6 capture, endpoint, DUID, address assignment, or live network was accessed; offline packet-level comparison remains planned.


The verified TLS loopback probe performs a real TLS handshake and fixed application-data exchange on 127.0.0.1 using a locally supplied certificate, mandatory trust validation, and hostname checking. Three unit tests, Python compilation, and an integration run passed in an isolated Linux container using temporary self-signed localhost certificate material. The integration negotiated TLS 1.3 with TLS_AES_256_GCM_SHA384 and successfully verified the localhost SAN. No external service or user device was accessed; no packet capture was collected, and private-key material was not committed.


The TLS loopback regression suite now includes a positive certificate-verification integration test and a negative hostname-mismatch test. Five tests passed in an assistant-executed isolated Linux run with Python 3.13.5 and OpenSSL 3.5.5; ephemeral certificate and key fixtures were created in temporary directories and were not committed. A separate standards-based note documents TLS 1.3 passive-capture visibility limits. Packet capture and comparison against endpoint socket results remain outstanding.
