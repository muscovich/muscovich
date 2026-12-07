# OpenSSL

## Purpose
OpenSSL is a toolkit and library implementing TLS and cryptographic primitives. Its command-line utilities are useful for inspecting certificates, testing local TLS services, and learning about cryptographic formats.

## Defensive uses
- Inspect certificate subjects, issuers, validity, and extensions.
- Verify a certificate chain using trusted CA material.
- Check the negotiated parameters of a local test TLS connection.
- Generate test certificates for isolated development environments.

## Safe starting point
Inspect a certificate file you own:
```bash
openssl x509 -in certificate.pem -noout -subject -issuer -dates
```
The command reads a PEM certificate and prints selected metadata without displaying its private key.

## Official resources
- Documentation: https://docs.openssl.org/
- Project: https://www.openssl.org/

## Limitations
Do not share private keys or private key passwords. A certificate's presence does not alone establish that a service is correctly configured or trustworthy.
