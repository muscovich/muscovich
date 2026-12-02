# HTTP Loopback Evidence Review

**Level:** Intermediate | **Estimated time:** 30-40 minutes
**Status:** Protocol review prepared; local server run and capture remain pending.

## Objective

Relate HTTP request and response semantics to the TCP byte stream. Use a loopback-only server so the test does not expose a service to the LAN.

## Scope

Use 127.0.0.1 only and synthetic text. Do not bind the service to all interfaces, expose it to a LAN, or send secrets over plain HTTP.

## Concepts

- A request contains a method, request target, version, headers, and optional body.
- A response contains a status line, headers, and optional body.
- Content-Length describes message-body length in octets when used.
- HTTP messages are carried over a TCP byte stream.
- One HTTP message is not guaranteed to map to one TCP segment.
- Wireshark may need HTTP Decode As on a non-standard port.

## Procedure

1. Follow the loopback server instructions in the existing HTTP exercise.
2. Confirm that the server binds only to 127.0.0.1.
3. Start a capture on the loopback interface with capture filter tcp port 8000.
4. Request /, /status, and /missing with curl -i.
5. Stop the capture and inspect tcp.port == 8000.
6. Use http.request and http.response where Wireshark decodes the messages.
7. If decoding is unavailable, use Follow TCP Stream and record the limitation.
8. Compare the request path, response status, Content-Type, Content-Length, and body for each request.

## Evidence table

| Path | Actual status | Content-Type | Content-Length | Body reviewed |
|---|---|---|---|---|
| / | Not collected | | | |
| /status | Not collected | | | |
| /missing | Not collected | | | |

## Analysis

A 404 response indicates that the server did not find a representation for the requested target according to its application behaviour. It does not mean the TCP connection failed. Conversely, a successful TCP handshake does not guarantee that the HTTP request was valid or that the application returned the intended content.

TCP may segment or coalesce writes. Use stream reassembly to reason about the HTTP message rather than assuming packet boundaries are message boundaries.

## Questions

1. Why is a 404 different from a TCP connection failure?
2. What does Content-Length measure?
3. Why can one HTTP response span multiple TCP segments?
4. Why is loopback a suitable scope for a plain HTTP teaching lab?
5. What can and cannot be concluded from an HTTP status code?

## Result status

No local execution output or packet capture was supplied. Actual status lines, headers, body lengths, and packet segmentation remain uncollected.

## References

- RFC 9110 - HTTP Semantics: https://www.rfc-editor.org/rfc/rfc9110
- RFC 9112 - HTTP/1.1: https://www.rfc-editor.org/rfc/rfc9112
- Python http.server: https://docs.python.org/3/library/http.server.html
- Wireshark HTTP filters: https://www.wireshark.org/docs/dfref/h/http.html
