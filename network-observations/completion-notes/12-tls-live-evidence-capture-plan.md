# TLS Live Evidence Capture Plan

**Evidence level:** Verified local loopback socket-level TLS experiment plus procedure and desk analysis. No packet capture or external-service evidence is included.

## Purpose

Extend the existing TLS handshake and certificate inspection procedure into a controlled evidence-collection plan. The goal is to correlate a normal client connection with the TLS handshake, certificate chain, negotiated protocol, and Linux trust verification.

## Safe scope

Use a host or disposable VM you own or are authorized to test. Use a normal HTTPS connection to a permitted service. Do not intercept other users' traffic, bypass certificate validation, or publish certificates containing private internal names.

## Procedure

1. Record the client and tool versions:
   `python3 --version`, `openssl version`, `wireshark --version`.
2. Start a capture on the authorised interface:
   `sudo tcpdump -i <interface> -nn -s 0 -w tls-evidence.pcap 'tcp port 443'`.
3. Run a normal client connection:
   `python3 -c "import ssl,socket; h='example.com'; c=ssl.create_default_context(); s=socket.create_connection((h,443),10); t=c.wrap_socket(s,server_hostname=h); print(t.version(),t.cipher(),t.getpeercert()); t.close()"`
4. Stop the capture and inspect with Wireshark filters:
   - `tcp.port == 443`
   - `tls.handshake`
   - `tls.handshake.type == 1`
   - `tls.handshake.type == 2`
   - `tls.handshake.type == 11`
5. Compare the client-reported protocol and cipher with the visible handshake fields.
6. Record whether certificate verification succeeded. Do not assume a valid TLS handshake proves the application is trustworthy.

## Observations to collect

- TLS version
- Negotiated cipher
- SNI name, redacted if private
- Certificate subject and issuer, redacted if needed
- Verification result
- ALPN result, if visible
- Handshake packet sequence
- Capture limitations, including TLS 1.3 encryption of later handshake details

## Local verified TLS exercise

The repository now includes `tools/tls_loopback_probe.py`, which creates a TLS server and client on IPv4 loopback only (`127.0.0.1`). The client requires a trusted CA and verifies the DNS hostname `localhost`; the two endpoints exchange fixed marker bytes. It reports negotiated TLS version/cipher and the peer DNS SAN without printing certificate or private-key contents.

Three unit tests and Python compilation passed. An assistant-executed integration run in an isolated Linux container used a temporary self-signed certificate with a `DNS:localhost` SAN. Client and server negotiated TLS 1.3 with `TLS_AES_256_GCM_SHA384`, hostname verification succeeded, and the marker exchange completed. The temporary certificate and private key were not committed.

This is genuine loopback socket-level TLS evidence, not a packet capture or evidence from the user's device. The next step is to capture only this controlled loopback exchange in an authorised local environment and compare the packet dissector's visible fields with the socket results. No external endpoint was contacted.

## References

- RFC 8446 - TLS 1.3: https://www.rfc-editor.org/rfc/rfc8446
- Python ssl module: https://docs.python.org/3/library/ssl.html
- OpenSSL s_client: https://docs.openssl.org/3.0/man1/openssl-s_client/
- Wireshark TLS display filter reference: https://www.wireshark.org/docs/dfref/t/tls.html


## TLS 1.3 packet visibility note

The companion `tls13-packet-evidence-boundaries.md` note clarifies that ClientHello and ServerHello are normally visible in a conventional passive capture, while EncryptedExtensions and later handshake messages are encrypted. Endpoint-side certificate verification and passive packet visibility must be reported as separate evidence sources. The note is standards-based desk research; it does not claim a packet capture was collected.
