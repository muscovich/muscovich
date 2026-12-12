# TLS 1.3 Handshake - Field Notes

**Entry type:** Protocol reading notes  
**Evidence status:** No live handshake or certificate chain was inspected.

## Handshake outline
TLS 1.3 reduces the number of round trips required for a typical full handshake. ClientHello advertises supported versions, cipher suites, key shares, signature algorithms, and extensions. The server selects parameters and provides its key share and certificate-related messages where certificate authentication is used.

Most handshake messages after ServerHello are encrypted. A passive capture therefore provides only a partial view unless suitable session secrets are available through an authorized debugging workflow.

## Fields worth recognizing
- Supported Versions extension
- Server Name Indication, where visible
- ALPN negotiation
- Key Share extension
- Certificate message, when available to the analyzer
- Finished messages
- Alerts and closure behavior

TLS 1.3 encrypts more handshake material than TLS 1.2. Encrypted ClientHello can further reduce passive visibility of the true server name.

## Defensive notes
A negotiated cipher suite is not a complete security assessment. Certificate validation, hostname verification, key management, protocol configuration, and application behavior all matter.

## Questions
1. Which ClientHello fields are visible in a normal capture?
2. What changes when Encrypted ClientHello is negotiated?
3. Which evidence confirms successful certificate validation?

## References
- RFC 8446: https://www.rfc-editor.org/rfc/rfc8446
- RFC 6066: https://www.rfc-editor.org/rfc/rfc6066
- RFC 9849: https://www.rfc-editor.org/rfc/rfc9849
- Wireshark TLS filters: https://www.wireshark.org/docs/dfref/t/tls.html
