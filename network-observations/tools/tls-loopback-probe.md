# Verified TLS Loopback Probe

This standard-library Python tool performs a real TLS handshake and a short application-data exchange entirely over IPv4 loopback (`127.0.0.1`). It provides reproducible local evidence for the TLS handshake learning exercise without contacting a public endpoint or capturing other users' traffic.

## Requirements

- Python 3.10 or later
- A local PEM server certificate and matching private key
- A CA PEM file that trusts that certificate

The certificate must contain `DNS:localhost` in Subject Alternative Name. For a self-signed lab certificate, the same certificate can be supplied as both `--cert` and `--ca`; keep the private key local and never commit it.

## Run

```bash
python tls_loopback_probe.py --cert localhost-cert.pem --key localhost-key.pem --ca localhost-cert.pem
```

The tool binds only to `127.0.0.1` on an ephemeral port, requires certificate validation, checks the hostname `localhost`, and exchanges fixed non-sensitive marker bytes. It reports the negotiated TLS version, cipher, hostname-verification result, certificate DNS SANs, and whether the expected application marker was returned. It does not print the certificate or private key.

## Interpretation and limits

- This is a real local TLS session, not a packet-capture analysis and not a test of an external service.
- `hostname_verified: true` means Python's client context accepted the certificate for `localhost` using the supplied trust anchor.
- The server and client negotiated parameters should agree for a successful session.
- The tool does not assess certificate revocation, public PKI deployment, browser behaviour, or network middleboxes.
- Do not disable `CERT_REQUIRED` or hostname checking to force a test to pass.
- Keep the private key, raw certificate files, and any packet capture out of the repository unless a reviewed, non-sensitive fixture is deliberately created.

## Validation

The repository tests cover loopback-only scope, missing-file handling, a successful trusted localhost handshake, and rejection of a trusted certificate whose SAN does not match `localhost`. The certificate-dependent tests create one-day self-signed fixtures with the OpenSSL CLI in temporary directories; they skip when OpenSSL is unavailable. Generated certificate/key material is never written into the repository.

## References

- Python ssl documentation: https://docs.python.org/3/library/ssl.html
- RFC 8446, TLS 1.3: https://www.rfc-editor.org/rfc/rfc8446
- RFC 9525, Service Identity in TLS: https://www.rfc-editor.org/rfc/rfc9525
