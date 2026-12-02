# TCP Retransmission Evidence Review

**Level:** Intermediate | **Estimated time:** 35-45 minutes
**Status:** Analysis worksheet prepared; live capture evidence remains pending.

## Objective

Distinguish retransmission indicators from proof of packet loss. Correlate sequence ranges, acknowledgements, timestamps, and capture limitations before drawing a conclusion.

## Safe scope

Use a PCAP created on your own system, a supplied training capture, or a capture you have permission to inspect. Do not deliberately disrupt a shared network or generate traffic against unrelated systems.

## Concepts

- TCP sequence numbers identify bytes in the stream.
- ACK numbers identify the next byte expected.
- Duplicate ACKs can indicate a gap in the received byte stream.
- Fast retransmission and retransmission timeout are different recovery paths.
- Reordering, asymmetric capture, packet loss before the capture point, and capture drops can produce similar appearances.
- Wireshark analysis labels are heuristics and must be checked against packet fields.

## Procedure

1. Open an authorised capture and record its source and known limitations.
2. Identify one TCP stream with the tcp display filter.
3. Select a packet and use Follow TCP Stream to establish the conversation.
4. Apply tcp.analysis.retransmission, then separately inspect tcp.analysis.fast_retransmission, tcp.analysis.duplicate_ack, and tcp.analysis.out_of_order.
5. If a candidate appears, compare its sequence number and payload length with earlier segments in the same direction.
6. Inspect acknowledgements from the receiver and determine whether the relevant byte range was acknowledged.
7. Record the elapsed time between the original segment and the suspected retransmission.
8. If no candidate appears, record that no retransmission was identified in this capture. Do not manufacture one.

## Interpretation method

For a segment with sequence number S and payload length L, the data byte range is S through S+L-1. The next expected byte after that segment is S+L, subject to TCP sequence-number wraparound. Compare the receiver's ACK value with this range.

A repeated sequence range is evidence consistent with retransmission. It does not, by itself, reveal where loss occurred or whether a packet was dropped. A capture at one endpoint sees only what reached that observation point.

## Observation table

| Frame | Time | Direction | Seq | Ack | Payload length | Wireshark label |
|---|---|---|---|---|---|---|
| Not collected | | | | | | |

## Questions

1. What does a cumulative ACK communicate?
2. How can duplicate ACKs indicate a missing segment?
3. Why is packet reordering a possible alternative explanation?
4. What is the difference between a fast retransmission and a timeout retransmission?
5. Why can a capture point affect retransmission analysis?

## Result status

No authorised PCAP was supplied. No retransmission, duplicate ACK, loss event, packet number, or timing measurement is claimed.

## References

- RFC 9293 - TCP: https://www.rfc-editor.org/rfc/rfc9293
- RFC 5681 - TCP Congestion Control: https://www.rfc-editor.org/rfc/rfc5681
- Wireshark TCP filters: https://www.wireshark.org/docs/dfref/t/tcp.html
