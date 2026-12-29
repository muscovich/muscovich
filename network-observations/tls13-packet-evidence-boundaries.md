# TLS 1.3 Packet-Evidence Boundaries

**Review type:** Standards-based desk research. No packet capture was collected for this note.

## Purpose

Explain which parts of a TLS 1.3 handshake can normally be interpreted from a passive packet capture and which parts are encrypted. This prevents a packet-analysis report from claiming that certificate or negotiated-extension details were visible when the capture did not contain decryption material.

## Visibility in a conventional TLS 1.3 handshake

- The ClientHello is sent before handshake traffic keys are established. Its contents, including the offered cipher suites and (when not protected by Encrypted ClientHello) the server name indication, are normally visible to a passive observer.
- The ServerHello is also visible. It carries the selected cipher suite and the key-share or pre-shared-key information needed to establish handshake traffic secrets.
- EncryptedExtensions is the first handshake message encrypted under the server handshake traffic secret. The subsequent certificate-authentication messages are also encrypted in a normal certificate-authenticated TLS 1.3 handshake.
- Therefore, a passive capture without session secrets generally cannot inspect the TLS 1.3 certificate chain or the protected negotiated extensions. It may still establish that encrypted handshake records followed ServerHello, but should not label their contents as decoded certificate evidence.

## Cipher-suite interpretation

A TLS 1.3 cipher-suite name identifies the record-protection AEAD algorithm and the HKDF hash. It does not, by itself, identify the key-exchange group or certificate signature algorithm. Those are negotiated through separate handshake parameters. Avoid inferring a complete cryptographic profile from the cipher-suite string alone.

## Practical evidence checklist

For an authorised capture, record separately:

1. Whether ClientHello and ServerHello were decoded.
2. The selected TLS version and cipher suite, if exposed in ServerHello.
3. Whether EncryptedExtensions and later handshake records were encrypted and undecoded.
4. Whether ECH or another privacy feature affects visibility of the server name.
5. Socket/API results from the endpoint, kept distinct from passive packet observations.
6. Whether any decryption secrets were used. Never publish session secrets or key-log files.

A successful endpoint-side certificate verification result is evidence about that endpoint's trust decision. It is not something a passive observer can infer solely from an encrypted TLS 1.3 certificate flight.

## References

- RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3*, especially Sections 4.1 and 4.3: https://www.rfc-editor.org/rfc/rfc8446
- Python 3.13 `ssl` documentation, certificate verification and hostname checking: https://docs.python.org/3.13/library/ssl.html

