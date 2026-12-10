# PCAP Summary Extension Plan

**Evidence level:** Design and test plan only. No new parser output or live capture result is included.

## Purpose

Extend the existing PCAP summary tooling with protocol, endpoint, and evidence-quality statistics while keeping output deterministic and privacy-aware.

## Proposed scope

Add a command-line mode that reports:

- Frame count
- Capture start and end timestamps
- IPv4 and IPv6 packet counts
- TCP, UDP, ICMP, and ICMPv6 counts
- Top redacted endpoint pairs
- TCP SYN, FIN, RST, and retransmission counts
- Number of malformed or unsupported packets
- Whether link-layer fields were available

## Safe implementation approach

1. Inspect the current parser before editing.
2. Add pure functions for classification and aggregation.
3. Use a small synthetic fixture set that contains only documentation addresses and non-sensitive payloads.
4. Add tests for:
   - Empty capture
   - IPv4 TCP
   - IPv6 UDP
   - Unsupported link type
   - Missing timestamps
   - Redaction behavior
5. Keep raw packet payloads out of summary output.
6. Document that synthetic fixtures are not evidence from a user's network.

## Suggested output schema

`summary_version`, `frame_count`, `protocol_counts`, `endpoint_counts`, `tcp_flags`, `parse_warnings`, `redaction_notes`.

## References

- Python argparse: https://docs.python.org/3/library/argparse.html
- Python unittest: https://docs.python.org/3/library/unittest.html
- PCAP file format overview: https://www.tcpdump.org/manpages/pcap-savefile.5.html
- Wireshark TShark fields: https://www.wireshark.org/docs/man-pages/tshark.html
