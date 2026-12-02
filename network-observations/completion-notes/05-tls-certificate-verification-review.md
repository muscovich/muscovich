# TLS Certificate Verification Review

**Level:** Intermediate | **Estimated time:** 35-45 minutes
**Status:** Protocol review prepared; live client verification remains pending.

## Objective

Distinguish TLS negotiation from certificate identity verification and understand why a completed handshake alone is not sufficient evidence of a trusted server identity.

## Safe scope

Use a normal client connection to a permitted test endpoint. Keep certificate verification enabled. Do not intercept other users' traffic, install interception certificates, or publish TLS session secrets.

## Concepts

- ClientHello offers protocol versions, cipher suites, and extensions.
- ServerHello selects negotiated parameters.
- SNI can identify the requested hostname in the handshake.
- ALPN negotiates an application protocol.
- Certificate path validation checks a chain to a trusted root.
- Hostname verification checks whether the certificate is valid for the requested DNS name.
- TLS 1.3 encrypts much of the handshake after ServerHello.
- Encrypted application data is not readable as HTTP without authorised session secrets.

## Procedure

1. Record OpenSSL and curl versions.
2. Run: openssl s_client -connect example.com:443 -servername example.com -verify_return_error -showcerts
3. Record negotiated TLS version, cipher suite, verification result, leaf certificate issuer, validity period, and SAN entries.
4. Run: curl -Iv https://example.com/
5. If capturing, use tls and tls.handshake display filters.
6. Inspect ClientHello and ServerHello fields visible to the capture.
7. Record which handshake details are encrypted or unavailable.
8. If verification fails, preserve the error and investigate it; do not disable verification to make the command succeed.

## Evidence table

| Item | Actual result |
|---|---|
| TLS version | Not collected |
| Cipher suite | Not collected |
| Verification result | Not collected |
| Leaf certificate SAN | Not collected |
| Issuer | Not collected |
| ALPN | Not collected |
| ClientHello observed | Not collected |
| ServerHello observed | Not collected |

## Analysis

A server can send a certificate that is expired, issued by an untrusted authority, or valid for a different hostname. Receiving a certificate is not equivalent to validating it. A client must check both trust and identity. TLS 1.3 also changes passive visibility: a packet capture may show the initial handshake records while later handshake content is encrypted.

## Questions

1. What is the difference between certificate chain validation and hostname verification?
2. Why should verify_return_error remain enabled?
3. What is the purpose of SNI?
4. What does ALPN negotiate?
5. Why may a passive TLS 1.3 capture not expose the certificate message?

## Result status

No live OpenSSL output, curl output, certificate chain, or PCAP was supplied. No negotiated parameters or verification success is claimed.

## References

- RFC 8446 - TLS 1.3: https://www.rfc-editor.org/rfc/rfc8446
- RFC 6066 - TLS Extensions including SNI: https://www.rfc-editor.org/rfc/rfc6066
- OpenSSL s_client: https://docs.openssl.org/3.0/man1/openssl-s_client/
- curl TLS certificate verification: https://curl.se/docs/sslcerts.html
