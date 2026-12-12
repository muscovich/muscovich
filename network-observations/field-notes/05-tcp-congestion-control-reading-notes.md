# TCP Congestion Control - Reading Notes

**Entry type:** Desk research  
**Evidence status:** No throughput experiment or algorithm comparison was run.

## Core concepts
TCP congestion control attempts to use network capacity without persistently overwhelming the path. Congestion control differs from receiver flow control: congestion control responds to network conditions, while the receive window protects the receiver from excess queued data.

Important concepts include congestion window, slow start, congestion avoidance, loss recovery, retransmission timeout, and acknowledgment behavior. Operating systems may use different congestion-control algorithms.

## Analysis cautions
A capture showing retransmissions does not by itself identify congestion as the cause. Loss, reordering, capture drops, offload behavior, and path asymmetry can complicate interpretation. A single throughput measurement is not enough to characterize an algorithm.

## Questions
1. How do congestion window and receive window differ?
2. Why can a retransmission occur without persistent congestion?
3. What is the role of duplicate acknowledgments?
4. Which Linux interface exposes the active congestion-control algorithm?

## References
- RFC 5681: https://www.rfc-editor.org/rfc/rfc5681
- RFC 6298: https://www.rfc-editor.org/rfc/rfc6298
- RFC 8985: https://www.rfc-editor.org/rfc/rfc8985
- Linux IP sysctl documentation: https://docs.kernel.org/networking/ip-sysctl.html
