# Linux Socket Buffers - Study Notes

**Entry type:** Linux systems reading notes  
**Evidence status:** No host buffer measurements were collected.

## Concepts
Socket send and receive buffers mediate between an application and the network stack. They affect how much data can be queued while an application or peer is slower than the producer. TCP also advertises receive-window information to communicate receiver capacity.

Linux exposes socket information through tools such as ss. Kernel-wide defaults and limits are distinct from values associated with an individual socket. Autotuning means a displayed buffer value should not automatically be interpreted as a fixed application limit.

## Defensive and operational relevance
Unexpected queue growth can contribute to latency and memory pressure. Buffer size alone is not a diagnosis. It should be considered alongside application read/write behavior, RTT, congestion, packet loss, and host resource utilization.

## Questions
1. What is the difference between SO_SNDBUF and SO_RCVBUF?
2. How does the TCP receive window relate to the receive buffer?
3. Which ss fields describe socket memory?
4. Why might increasing buffers not solve an application throughput problem?

## References
- socket(7): https://man7.org/linux/man-pages/man7/socket.7.html
- ss(8): https://man7.org/linux/man-pages/man8/ss.8.html
- Linux TCP documentation: https://docs.kernel.org/networking/tcp.html
