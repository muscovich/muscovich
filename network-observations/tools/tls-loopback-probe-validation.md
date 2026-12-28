# TLS Loopback Probe - Validation Record

**Evidence type:** Assistant-executed local loopback integration and unit tests. No external endpoint, user device, or third-party traffic was contacted or inspected.

## Environment

- Date: 2026-12-28
- Python: 3.13.5
- OpenSSL: 3.5.5 (27 Jan 2026)
- Platform: isolated Linux container
- Dependencies: Python standard library; OpenSSL CLI used only to create a temporary test certificate

## Unit tests

Command:

```bash
python3 -m unittest -v
```

Observed result:

```text
Ran 3 tests in 0.004s

OK
```

The tests cover the fixed loopback destination and marker separation, missing certificate rejection, and missing private-key rejection.

Python compilation also completed successfully:

```bash
python3 -m py_compile tls_loopback_probe.py test_tls_loopback_probe.py
```

## Loopback integration

A temporary self-signed certificate was generated with a DNS SAN of `localhost`. The certificate and private key were held in a temporary directory and removed when the run completed. The client trusted that certificate explicitly and retained hostname verification and `CERT_REQUIRED`.

Observed integration result:

- Client and server negotiated TLS 1.3.
- Both reported cipher `TLS_AES_256_GCM_SHA384`.
- Client certificate verification and hostname verification succeeded.
- Peer DNS SAN reported `localhost`.
- The fixed application marker and acknowledgement were exchanged successfully.
- The listener was bound to `127.0.0.1` only.

These are actual results from the assistant-executed local loopback test, not observations from the user's computer or a public service.

## Limitations

- No packet capture was collected, so this validates the socket-level TLS handshake and application exchange, not packet dissector output.
- The self-signed certificate was trusted explicitly for this isolated test; this does not establish public-CA trust.
- Certificate revocation, browser trust stores, ALPN negotiation, and network middleboxes were not tested.
- No certificate or private-key material is included in the repository.
