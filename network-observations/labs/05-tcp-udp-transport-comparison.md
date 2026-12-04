# TCP and UDP Transport Comparison

**Level:** Intermediate | **Estimated time:** 35-50 minutes
**Status:** Procedure and protocol comparison prepared; no local traffic capture or measured result is included.

## Objective

Compare TCP and UDP behaviour using ordinary local client/server traffic. Relate transport-layer properties to packet fields and application requirements.

## Safe scope

Run both endpoints on the same computer using loopback only. Use synthetic text and a short test duration. Do not expose the test service to a LAN or generate high-volume traffic.

## Concepts

- TCP provides a reliable, ordered byte stream with connection establishment and acknowledgement mechanisms.
- UDP provides datagrams without TCP's connection establishment or built-in retransmission and ordering.
- Both protocols use source and destination ports.
- UDP preserves datagram boundaries; TCP presents a byte stream to applications.
- Application protocols can implement their own reliability or sequencing over UDP.
- A UDP socket can be associated with a local endpoint without a TCP-style handshake.

## Required tools

- Python 3
- Wireshark or tcpdump
- `ss`

## Procedure

1. Confirm loopback is available and use only `127.0.0.1`.
2. In one terminal, run a small Python TCP echo server bound to `127.0.0.1` on port 9001.
3. In a second terminal, run a matching TCP client that sends a short non-sensitive string and prints the response.
4. Repeat with a UDP echo server/client on port 9002.
5. Capture only loopback traffic on ports 9001 and 9002.
6. Apply Wireshark filters `tcp.port == 9001` and `udp.port == 9002`.
7. Compare TCP SYN/ACK/FIN behaviour with the UDP datagram exchange.
8. Inspect local socket state using `ss -tan` and `ss -uan`.
9. Record packet count and payload lengths from your capture, without assuming one application write equals one TCP segment.

## Observation worksheet

| Property | TCP test | UDP test |
|---|---|---|
| Transport protocol | Not collected | Not collected |
| Local port | Not collected | Not collected |
| Handshake visible | Not collected | Not collected |
| Application data observed | Not collected | Not collected |
| Socket state | Not collected | Not collected |
| Teardown/termination | Not collected | Not collected |

## Interpretation notes

TCP's handshake establishes transport state and negotiates options before application data is exchanged. UDP sends a datagram without a transport handshake. This does not mean UDP applications cannot be reliable; reliability can be implemented at a higher layer. Conversely, TCP reliability does not guarantee that an application request succeeded.

## Questions

1. What does TCP's three-way handshake establish?
2. Why is UDP described as connectionless?
3. Why can TCP split or combine application writes across segments?
4. What does a UDP datagram boundary preserve?
5. Can an application build reliability over UDP? Give one example.
6. Why does a successful transport exchange not prove application-level correctness?

## Expected learning outcomes

You should be able to distinguish TCP and UDP packet structure, explain their service models, correlate packet observations with local socket state, and avoid equating transport success with application success.

## Result status

No script output, socket listing, packet count, or capture was supplied. No measured TCP/UDP comparison is claimed.

## References

- RFC 9293 - Transmission Control Protocol: https://www.rfc-editor.org/rfc/rfc9293
- RFC 768 - User Datagram Protocol: https://www.rfc-editor.org/rfc/rfc768
- Python socket documentation: https://docs.python.org/3/library/socket.html
- Wireshark TCP display filter reference: https://www.wireshark.org/docs/dfref/t/tcp.html
- Wireshark UDP display filter reference: https://www.wireshark.org/docs/dfref/u/udp.html
