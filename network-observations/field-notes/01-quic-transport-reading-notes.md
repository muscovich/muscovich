# QUIC Transport - Reading Notes

**Entry type:** Desk research and study notes  
**Evidence status:** No QUIC session was captured or tested for this entry.

## Core model
QUIC is a secure transport protocol built on UDP. It integrates TLS 1.3 handshake functions, provides reliable streams, and supports multiple independent streams within a connection. QUIC implements transport reliability and congestion control in user space rather than relying on the host TCP implementation.

A QUIC connection uses connection IDs rather than relying exclusively on the traditional four-tuple. This supports connection migration when a client network path changes, subject to protocol validation.

## Packet-analysis notes
- UDP is the visible transport layer in an ordinary capture.
- Initial QUIC packets expose information for version negotiation and parts of connection establishment, but much handshake and application data is protected.
- UDP port 443 alone does not prove traffic is QUIC or HTTP/3.
- Connection IDs can change and should not be treated as permanent user identifiers.

## Defensive interpretation
A monitor should distinguish UDP/443 from confirmed QUIC. Blocking all UDP/443 can affect legitimate HTTP/3 and may cause fallback to TCP-based HTTP.

## Questions
1. Which QUIC fields remain observable without TLS secrets?
2. How does connection migration appear in a capture?
3. How does a QUIC stream differ from a TCP byte stream?

## References
- RFC 9000: https://www.rfc-editor.org/rfc/rfc9000
- RFC 9001: https://www.rfc-editor.org/rfc/rfc9001
- RFC 9114: https://www.rfc-editor.org/rfc/rfc9114
- Wireshark QUIC filters: https://www.wireshark.org/docs/dfref/q/quic.html
