# TLS Handshake and Certificate Inspection

**Level:** Intermediate | **Estimated time:** 35-45 minutes  
**Focus:** TLS negotiation, ClientHello, ServerHello, SNI, ALPN, certificate chain, certificate verification, encrypted application data

## 1. Learning objective

Establish a normal TLS connection to a public test endpoint, inspect the negotiated protocol and certificate information, and identify which handshake details are visible in a packet capture. Understand the difference between observing a TLS handshake and decrypting application data.

This is a client-side protocol inspection exercise. It does not attempt to bypass certificate validation or intercept another user's traffic.

## 2. Concepts

- TLS protects application traffic using negotiated cryptographic parameters.
- ClientHello contains client-offered parameters and extensions.
- ServerHello indicates the server's selected parameters.
- A certificate authenticates the server identity when certificate-based authentication is used.
- Certificate validation checks trust and identity; merely receiving a certificate is not enough.
- ALPN (Application-Layer Protocol Negotiation) can negotiate an application protocol such as HTTP/2.
- SNI (Server Name Indication) can indicate the hostname requested by the client, unless privacy mechanisms such as Encrypted ClientHello are in use.
- In TLS 1.3, much of the handshake after ServerHello is encrypted. A passive capture may not expose certificate contents or all handshake details.
- Encrypted application data is not normally readable as HTTP text without appropriate session secrets and authorised decryption.

## 3. Safe scope

Use a normal client connection to `example.com:443`. This is an ordinary TLS client handshake, not a vulnerability scan. Do not disable certificate verification, install interception certificates, collect other users' traffic, or publish session secrets.

If your organisation or network has rules for external connections, follow them. Do not upload packet captures or TLS key logs containing sensitive session material.

## 4. Required tools

- OpenSSL with `s_client`, if installed
- curl
- Wireshark (optional but recommended)

## 5. Procedure

### Step 1 - Record your environment

Record operating system/version, OpenSSL version, curl version and TLS backend, Wireshark version (if used), date/time, and destination hostname.

```bash
openssl version
curl --version
```

On Windows, these commands work in PowerShell or Command Prompt if the tools are installed and on PATH. If OpenSSL is unavailable, continue with curl and Wireshark.

### Step 2 - Inspect a TLS connection with OpenSSL

Run:

```bash
openssl s_client -connect example.com:443 -servername example.com -verify_return_error -showcerts
```

The `-servername` option sends the intended hostname through SNI. `-verify_return_error` makes verification errors fail the connection rather than silently continuing. `-showcerts` displays the certificate list sent by the server.

Record whether the handshake completed, negotiated protocol version, cipher suite, verification result/errors, leaf certificate subject and issuer, validity dates, Subject Alternative Names (SANs), and whether intermediate certificates were sent.

Exit the interactive client with Ctrl+C after recording the output. Do not remove `-verify_return_error` to make an error disappear. Investigate the cause instead.

If the server, local trust store, or network prevents the connection, record the exact error and continue with the curl step. Do not claim successful verification if the tool did not report one.

### Step 3 - Inspect the connection with curl

Run:

```bash
curl -Iv https://example.com/
```

The `-I` option requests response headers only; `-v` prints connection and TLS diagnostic information. Keep certificate verification enabled (the default). Record TLS version/cipher details if reported, certificate verification outcome, negotiated HTTP protocol (if reported), and HTTP response status.

A successful HTTP response is not a complete security assessment. This step only confirms what this client observed for this connection.

### Step 4 - Capture the handshake (optional)

Start Wireshark on the active network interface, then run the OpenSSL or curl connection again. Stop the capture immediately after the handshake and response complete.

Useful display filters:

| Filter | Purpose |
|---|---|
| `tls` | TLS packets Wireshark identifies |
| `tls.handshake` | TLS handshake messages |
| `tls.handshake.type == 1` | ClientHello |
| `tls.handshake.type == 2` | ServerHello |
| `tcp.port == 443` | TCP traffic on the usual HTTPS port |

Select ClientHello and inspect supported versions, cipher suites, extensions, SNI (if present), and ALPN protocols (if offered). Select ServerHello and inspect the selected version and cipher suite where Wireshark exposes them.

With TLS 1.3, do not expect a passive capture to reveal every later handshake message. After ServerHello, handshake messages such as EncryptedExtensions and Certificate are encrypted. A visible TLS record or encrypted application-data label does not reveal the underlying HTTP content.

### Step 5 - Inspect certificate identity and trust

Use the OpenSSL output to compare the hostname you connected to, certificate Subject Alternative Name entries, issuer and certificate chain, verification result, and certificate validity period.

A certificate's Common Name alone is not a sufficient modern hostname check; inspect SAN entries. A chain can be present but still fail verification. A certificate within its validity dates can still be untrusted or issued for a different hostname.

### Step 6 - Optional TShark summary

If TShark is installed and you saved a capture, list visible TLS handshake fields:

```bash
tshark -r tls-handshake.pcapng -Y 'tls.handshake' -T fields -e frame.number -e frame.time_relative -e ip.src -e ip.dst -e tls.handshake.type -e tls.handshake.version
```

Replace the filename with your capture's actual name. Field availability depends on TShark version and what Wireshark can dissect from the capture. An empty field is not proof that a value was absent from the actual connection.

## 6. Observation table

| Item | Actual observation |
|---|---|
| TLS connection completed? | |
| Negotiated TLS version | |
| Cipher suite | |
| ALPN result | |
| SNI visible in capture? | |
| ClientHello visible? | |
| ServerHello visible? | |
| Certificate details available in OpenSSL? | |
| Certificate verification result | |
| Certificate hostname matches target? | |
| HTTP protocol/status from curl | |
| Capture limitations | |

## 7. Analysis questions

1. What is the purpose of the TLS ClientHello?
2. What information does the ServerHello establish?
3. What is the role of SNI?
4. What does ALPN negotiate?
5. Why is receiving a certificate different from successfully verifying it?
6. Why should the certificate SAN be checked against the requested hostname?
7. Why might a passive TLS 1.3 capture show ClientHello and ServerHello but not readable certificate details?
8. What is the difference between TLS encryption and certificate-based authentication?
9. Why should certificate verification not be disabled simply to make a connection succeed?
10. What can you legitimately conclude from a successful TLS handshake, and what remains outside the scope of this test?

## 8. Expected learning outcomes

You should be able to identify key TLS handshake messages, interpret negotiated connection parameters, explain certificate identity and trust checks, and describe the visibility limits of a passive TLS 1.3 capture.

## 9. Limitations and reporting standard

This exercise tests one client connection to one public endpoint at one point in time. Server configuration, DNS resolution, network middleboxes, local trust stores, OpenSSL/curl versions, and TLS resumption can affect the observed result. A resumed session may not show the same full handshake as a new connection.

Do not claim that a service is secure based only on a successful handshake. This lab does not test application vulnerabilities, server hardening, certificate lifecycle management, key compromise, or every client/server configuration.

Do not publish private keys, session secrets, TLS key-log files, or unredacted captures. Keep certificate observations to the minimum required for the write-up.

## 10. Suggested write-up

Document destination and scope, tool versions, exact commands, negotiated TLS details, certificate verification outcome, packet observations, analysis, limitations, and one follow-up question. Record only results you actually observed.

## 11. Primary references

1. [RFC 8446 - The Transport Layer Security (TLS) Protocol Version 1.3](https://www.rfc-editor.org/rfc/rfc8446)
2. [OpenSSL - s_client documentation](https://docs.openssl.org/master/man1/openssl-s_client/)
3. [Wireshark Display Filter Reference - TLS](https://www.wireshark.org/docs/dfref/t/tls.html)
4. [RFC 6066 - TLS Extensions: Server Name Indication](https://www.rfc-editor.org/rfc/rfc6066)
5. [RFC 7301 - ALPN Extension](https://www.rfc-editor.org/rfc/rfc7301)

---

**Research standard:** A visible TLS handshake provides evidence about negotiation and authentication for one connection. It does not, by itself, establish the overall security of the endpoint or application.


## 12. Completion notes - analysis and evidence status

**Completion type:** Desk-based analysis of the procedure and protocol questions.  
**Execution status:** No OpenSSL/curl output or packet capture from the user's computer was supplied. Negotiated values and certificate details are not invented.

### Environment and execution record

| Item | Record |
|---|---|
| Target in procedure | `example.com:443` |
| User operating system | Not confirmed in this write-up |
| OpenSSL output from user's device | Not supplied |
| curl output from user's device | Not supplied |
| Negotiated TLS version and cipher | Not collected |
| Certificate chain and SAN | Not collected |
| Verification result | Not collected |
| Wireshark capture | Not supplied |
| Evidence status | Requires local execution |

### Analysis answers

1. **What is the purpose of ClientHello?**  
   It begins the handshake and offers the client's supported TLS parameters, including protocol versions, cipher suites, key shares, and extensions.

2. **What information does ServerHello establish?**  
   It indicates the server's selected connection parameters and contributes to establishing the shared cryptographic keys.

3. **What is the role of SNI?**  
   SNI allows a client to indicate the hostname it is trying to reach during the TLS handshake, which helps a server hosting multiple names select the appropriate configuration and certificate. Encrypted ClientHello can protect this information where supported and used.

4. **What does ALPN negotiate?**  
   It selects the application protocol to use over the TLS connection, for example HTTP/2 or HTTP/1.1.

5. **Why is receiving a certificate different from successfully verifying it?**  
   Receiving only means the server sent certificate data. Verification additionally checks whether the chain leads to a trusted authority, whether the certificate is valid for the requested hostname, and whether relevant validity and policy checks pass.

6. **Why check SAN against the requested hostname?**  
   The Subject Alternative Name extension contains the identities the certificate is valid for. The client must verify that the hostname it intended to contact is covered by the certificate.

7. **Why might a passive TLS 1.3 capture show ClientHello and ServerHello but not readable certificate details?**  
   In TLS 1.3, handshake messages after ServerHello, including Certificate in a certificate-authenticated full handshake, are encrypted. A passive observer without authorised session secrets cannot normally read their contents.

8. **What is the difference between TLS encryption and certificate-based authentication?**  
   Encryption protects confidentiality and integrity of traffic. Certificate-based authentication uses a certificate and proof of private-key possession to authenticate an endpoint's identity. A TLS connection can also use a pre-shared key (PSK) mode rather than a certificate.

9. **Why should certificate verification not be disabled to make a connection succeed?**  
   Disabling verification can allow an attacker or intermediary to impersonate the server without the client detecting the identity/trust failure. The cause of the verification error should be investigated instead.

10. **What can be concluded from a successful TLS handshake?**  
    It supports the conclusion that the client and server negotiated a TLS session and completed the required handshake for that connection. It does not prove the application is free of vulnerabilities, the server is correctly configured in every respect, or all users and connections are protected.

### Expected packet-level interpretation

For a full TLS 1.3 handshake using certificate authentication, the client sends ClientHello; the server responds with ServerHello and then encrypted handshake messages including EncryptedExtensions, Certificate, CertificateVerify, and Finished. Application data is protected after the handshake. A resumed PSK handshake can have a different message sequence and may omit the certificate exchange.

### Evidence-based conclusion

TLS handshake inspection can establish which parameters a particular client offered and which the server selected, while certificate verification establishes whether the client accepted the server identity under its trust and hostname checks. A passive TLS 1.3 capture does not expose all handshake contents or application data. No particular negotiated version, cipher suite, certificate identity, or verification result is claimed here because the user's command output and capture were not available.

**Follow-up:** Run the OpenSSL and curl commands from the target machine with verification enabled, then add the actual negotiated values, certificate SAN/issuer, verification result, and Wireshark observations.


## 13. Windows 11 alternative - PowerShell and curl

This section provides a Windows-native route through the same learning objectives. It does not require a Linux VM or changing certificate settings.

### Environment record

Open PowerShell and run:

```powershell
$PSVersionTable.PSVersion
curl.exe --version
```

### Inspect a normal TLS connection

Run:

```powershell
curl.exe -Iv https://example.com/
```

Keep the default certificate verification enabled. Record the TLS version, cipher, certificate verification message, ALPN/HTTP protocol, and HTTP status if curl reports them. The exact diagnostic lines depend on the curl build and its TLS backend.

Then run a normal PowerShell web request:

```powershell
try {
    $response = Invoke-WebRequest -Uri "https://example.com/" -Method Head
    [pscustomobject]@{
        StatusCode = [int]$response.StatusCode
        HttpVersion = $response.BaseResponse.Version.ToString()
        Server = $response.Headers["Server"]
    } | Format-List
}
catch {
    $_.Exception.Message
}
```

This confirms only what the local PowerShell client observed. Do not use options or callbacks that ignore certificate errors.

### Evidence record

Paste the relevant output into the observation table in Section 6. Remove any local proxy, internal hostname, or other private environment details before publishing. Do not include private keys or TLS key-log files.

| Evidence item | Status |
|---|---|
| PowerShell and curl versions | Not yet collected from user's PC |
| curl TLS diagnostics | Not yet collected |
| Certificate verification | Not yet collected |
| HTTP response details | Not yet collected |
| Packet capture | Optional; not required for the Windows alternative |

### Windows-specific limitation

The commands above do not provide a packet-level view of ClientHello and ServerHello. Wireshark can provide that view if it is already installed and the user captures their own connection. The TLS interpretation and limitations in Sections 2, 7, 9, and 12 still apply.

**Evidence status:** Procedure adapted for Windows 11; live execution output remains pending. No negotiated TLS values or certificate identity are asserted.


## 14. Windows 11 execution evidence - user-supplied output

**Execution status:** Executed by the user in Windows PowerShell on 30 November 2026. The following is a redacted interpretation of the supplied `curl.exe -Iv https://example.com/` output.

### Observations

| Item | Observed result |
|---|---|
| Client | curl 8.22.0 (shown in User-Agent) |
| TLS backend | Schannel (Windows TLS backend, shown in diagnostics) |
| DNS result | Two IPv4 addresses returned; no IPv6 address returned in this lookup |
| Connection | TCP connection to example.com:443 established |
| ALPN offer | HTTP/1.1 |
| ALPN result | Server accepted HTTP/1.1 |
| HTTP request | HEAD / |
| HTTP response | HTTP/1.1 200 OK |
| Server header | cloudflare |
| Certificate subject/issuer/SAN | Not shown in supplied output |
| Negotiated TLS version/cipher | Not shown in supplied output |
| Explicit certificate verification line | Not shown in supplied output |
| Packet capture | Not supplied |

### Interpretation

The output shows that curl established a connection to the HTTPS endpoint, completed the request, and received an HTTP 200 response. Schannel was used as the TLS backend. The diagnostics show that the client offered HTTP/1.1 through ALPN and the server accepted HTTP/1.1.

The supplied output does **not** expose the negotiated TLS version, cipher suite, certificate subject, issuer, SAN, or an explicit certificate verification result. No values for those fields are inferred. The absence of a reported TLS error alongside a completed HTTPS request is consistent with the normal Windows certificate-validation path succeeding for this request, but the output is not a detailed certificate-chain report.

The Schannel renegotiation messages were reported by curl during the connection. They are recorded as observed diagnostics; this output alone is insufficient to determine why the peer requested renegotiation or to classify it as a security issue.

### Evidence-based conclusion

A Windows curl client using Schannel connected to example.com over HTTPS, negotiated HTTP/1.1 via ALPN, and received HTTP 200 OK. The TLS version, cipher, and certificate identity remain unverified from this evidence. A follow-up certificate inspection would be needed to record those fields.

**Privacy note:** Local interface addresses, source ports, and other local network identifiers have been omitted from this public research record.
