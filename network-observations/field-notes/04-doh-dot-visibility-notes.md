# DNS over HTTPS and DNS over TLS - Visibility Notes

**Entry type:** Desk research  
**Evidence status:** No encrypted DNS session was captured.

## Protocol distinction
DNS over TLS commonly carries DNS messages over a dedicated TLS connection, conventionally using TCP port 853. DNS over HTTPS carries DNS messages within HTTPS requests and responses. DoH commonly uses HTTP/2 or HTTP/3 and therefore shares infrastructure with ordinary web traffic.

Both protect DNS message contents in transit between the client and selected resolver. They do not automatically conceal destination IP addresses, timing, or traffic volume.

## Monitoring considerations
- A port number is a clue, not definitive protocol identification.
- DoH can be difficult to distinguish from other HTTPS without endpoint telemetry or additional context.
- Monitoring should account for approved resolver configuration and endpoint policy.
- Resolver identity and endpoint configuration are useful correlation points.

## Questions
1. What metadata remains visible to a passive observer?
2. How does DoH over HTTP/3 differ from DoH over HTTP/2?
3. What endpoint evidence can identify the configured resolver?

## References
- RFC 7858: https://www.rfc-editor.org/rfc/rfc7858
- RFC 8484: https://www.rfc-editor.org/rfc/rfc8484
- RFC 9250: https://www.rfc-editor.org/rfc/rfc9250
