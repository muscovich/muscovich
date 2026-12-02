# TCP Handshake Evidence Review

**Level:** Intermediate | **Estimated time:** 30-40 minutes
**Status:** Analysis worksheet prepared; live capture evidence remains pending.

## Objective

Explain how a TCP connection is established and identify the minimum packet evidence needed to support a claim that a three-way handshake occurred.

## Scope

Use a capture from a system you own or are authorised to monitor. Do not capture unrelated users or publish raw captures. This document contains protocol analysis, not observations from the repository owner's device.

## Concepts

- SYN requests connection establishment and consumes one sequence number.
- SYN-ACK acknowledges the peer's SYN and advertises the responder's initial sequence number.
- The final ACK acknowledges the responder's SYN.
- Sequence numbers identify byte positions, while acknowledgement numbers identify the next byte expected.
- Wireshark relative sequence numbers are a display convenience; record whether relative or raw values are shown.

## Reproducible procedure

1. Start Wireshark on the interface used by your own test connection.
2. Start a short capture before generating traffic.
3. Generate one ordinary connection to a service you are authorised to contact, or use the local HTTP service from the existing loopback exercise.
4. Stop the capture and apply: tcp.flags.syn == 1
5. Identify the SYN, SYN-ACK, and final ACK belonging to the same TCP stream.
6. Apply: tcp.stream eq N, replacing N with the observed stream number.
7. Record frame number, timestamp, direction, ports, sequence number, acknowledgement number, flags, and TCP options.
8. Check whether the capture began before the first SYN and whether both directions are visible.

## Evidence worksheet

| Handshake stage | Frame | Flags | Seq | Ack | Options |
|---|---|---|---|---|---|
| Client SYN | Not collected | | | | |
| Server SYN-ACK | Not collected | | | | |
| Client ACK | Not collected | | | | |

The table is intentionally blank. Do not fill it with example values and present them as captured evidence.

## Analysis

A complete handshake is supported by three packets in the same flow: an initiating SYN, a SYN-ACK acknowledging that SYN, and an ACK acknowledging the responder's SYN. A SYN packet alone proves only that an initiation attempt was visible at the capture point. It does not prove the remote endpoint received it or accepted the connection.

If only one direction is visible, the capture may be affected by interface selection, capture placement, offload behaviour, or a missing return path. A successful application connection can also be absent from a capture started after the handshake.

## Questions

1. Why does SYN consume sequence space?
2. What does the acknowledgement number in SYN-ACK acknowledge?
3. Why is a SYN without a visible SYN-ACK inconclusive?
4. How can TCP options such as MSS and window scale affect later traffic?
5. Why must the three packets be associated with the same stream?

## Result status

No packet capture was supplied for this analysis. The live packet numbers, timestamps, ports, sequence values, and TCP options remain uncollected.

## References

- RFC 9293 - Transmission Control Protocol: https://www.rfc-editor.org/rfc/rfc9293
- Wireshark TCP display filters: https://www.wireshark.org/docs/dfref/t/tcp.html
- Wireshark User's Guide: https://www.wireshark.org/docs/wsug_html_chunked/
