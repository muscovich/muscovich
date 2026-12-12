# DNSSEC Validation - Study Notes

**Entry type:** Desk research  
**Evidence status:** No DNSSEC validation test or signed-zone capture was performed.

## Purpose
DNSSEC adds origin authentication and integrity protection to DNS data through digital signatures and a chain of trust. It does not encrypt DNS queries or hide queried names.

## Important record types
- DNSKEY publishes public keys used for validation.
- DS links a child zone to its parent through a digest of a key.
- RRSIG carries a signature over a DNS resource-record set.
- NSEC and NSEC3 support authenticated denial of existence.
- The AD flag reports authenticated-data status from a resolver context; it is not a general guarantee that a domain is benign.

Validation is performed by a validating resolver. A client receiving an answer generally relies on that resolver unless it independently validates the chain.

## Defensive interpretation
DNSSEC can help detect forged or modified DNS data, but it does not establish that a domain is benign or that a web service is trustworthy. A correctly signed malicious domain can still resolve.

## Questions
1. How is a DS record linked to a DNSKEY?
2. What does the AD flag indicate?
3. Why does DNSSEC not provide confidentiality?
4. What distinguishes an unsigned delegation from validation failure?

## References
- RFC 4033: https://www.rfc-editor.org/rfc/rfc4033
- RFC 4034: https://www.rfc-editor.org/rfc/rfc4034
- RFC 4035: https://www.rfc-editor.org/rfc/rfc4035
- RFC 5155: https://www.rfc-editor.org/rfc/rfc5155
