# IPv4 Path MTU Discovery - Desk Analysis and Evidence Boundary

**Completion type:** Protocol analysis and review of the reproducible lab procedure  
**Execution status:** No namespace topology, ping test, or packet capture was run for this analysis. No live packet results are claimed.  
**Scope:** IPv4 PMTU Discovery, ICMP feedback, fragmentation, capture-point interpretation, and IPv6 comparison.

## 1. Research question

How does IPv4 forwarding behave when a packet exceeds the outgoing interface MTU, and what evidence distinguishes a packet rejected because DF is set from a datagram fragmented when fragmentation is permitted?

## 2. Protocol analysis

### Interface MTU and path MTU

An interface MTU is the maximum IP packet size that can be transmitted over that interface without fragmentation at that link. The path MTU is the minimum MTU across the relevant path from source to destination. A source can therefore send a packet that fits its local interface but exceeds a smaller MTU farther along the route.

For the lab topology, the client-facing link is configured for 1500 bytes and the router's server-facing link for 1200 bytes. A 1100-byte ICMP echo payload normally produces a 1128-byte IPv4 packet when using a 20-byte IPv4 header and an 8-byte ICMP header. A 1400-byte echo payload normally produces a 1428-byte IPv4 packet. These are calculated expectations for the specified common header sizes, not measurements from a capture.

### DF set: fragmentation prohibited

When the IPv4 Don't Fragment flag is set, a router cannot fragment the packet to fit a smaller outgoing MTU. If the packet is too large to forward, the router should discard it and return ICMPv4 Destination Unreachable, Type 3, Code 4 (fragmentation needed and DF set), subject to ICMP generation and delivery conditions.

RFC 1191 defines the Path MTU Discovery procedure and the next-hop MTU information carried in this ICMP message. The source can use the feedback to reduce the size of subsequent packets. ICMP filtering or loss can prevent the source from receiving the feedback, which can cause PMTU black-hole symptoms.

### DF clear: fragmentation permitted

When DF is clear, an IPv4 router may fragment a datagram to fit the outgoing link MTU. Each fragment has its own IPv4 header. The fragment offset identifies the position of that fragment's payload in the original datagram, in units of eight bytes. The More Fragments (MF) flag is set when additional fragments follow; the final fragment has MF clear.

The first fragment contains the beginning of the original IP payload, including the ICMP header in this lab. Later fragments may not contain the ICMP header. The destination reassembles the fragments before delivering the original datagram to ICMP.

The exact fragment count and lengths must be read from an actual capture. They depend on header sizes, options, MTU, and implementation behaviour. This analysis does not assert a fragment count.

### Why capture location matters

A capture on the client interface can show the original outgoing packet and an ICMP error returning from the router. A capture on the server-facing interface can show the fragments after the router has forwarded and fragmented the datagram. A server-side capture is therefore better placed to inspect the fragments that arrive at the destination link, while the client-side capture is useful for observing the source's original probe and returned PMTU feedback.

A single capture point cannot establish every event on the path. Packet offload, capture timing, filtering, and the selected interface can also affect what is visible.

### IPv6 comparison

IPv6 routers do not fragment packets in transit. If a packet is too large for the next link, the router discards it and sends ICMPv6 Packet Too Big (Type 2). The source is responsible for adapting packet size and, where necessary, using the IPv6 Fragment extension header. IPv6 PMTU Discovery is specified in RFC 8201.

## 3. Analysis answers

1. **Why can the client send a 1400-byte ICMP payload onto the first link?**  
   The first link's configured MTU is 1500 bytes. With ordinary 20-byte IPv4 and 8-byte ICMP headers, the resulting 1428-byte packet fits that link. The smaller MTU is encountered later at the router's egress interface.

2. **What is the difference between interface MTU and path MTU?**  
   Interface MTU applies to one link interface. Path MTU is the smallest relevant MTU along the route between the endpoints.

3. **Why does the router return ICMP Type 3 Code 4 when DF is set?**  
   The packet cannot fit the outgoing interface MTU and DF prohibits fragmentation. The ICMP error informs the source that forwarding failed because fragmentation would be required.

4. **What does the advertised next-hop MTU represent?**  
   It indicates the MTU of the next hop/link that constrained forwarding, allowing the source to update its path-size estimate. It is not a measurement of every link in the path.

5. **Why might the ICMP error appear in the client capture but not the server capture?**  
   The router sends the error back toward the source. It is not forwarded to the destination as part of the original datagram. A capture on the client-facing path is positioned to observe it.

6. **What does MF indicate?**  
   MF indicates that more fragments of the original datagram follow. The final fragment has MF clear.

7. **Why might later fragments not show ICMP type and code?**  
   The ICMP header is at the beginning of the original IP payload. Later fragments can contain only subsequent portions of that payload and therefore do not contain the ICMP header fields.

8. **Why must the destination reassemble fragments?**  
   The upper-layer protocol receives the original datagram, not independent pieces. IPv4 reassembly reconstructs the original payload using fragment identification, offsets, and flags.

9. **Why does a successful DF-clear ping not prove PMTUD succeeded?**  
   The router may have fragmented the datagram and delivered it successfully. That demonstrates delivery with fragmentation permitted, not successful discovery and enforcement of the path MTU at the source.

10. **What could cause ICMP feedback to be missing?**  
    ICMP filtering, routing problems, packet loss, or implementation and middlebox behaviour can prevent the message from reaching the source. A source may then continue sending packets that are too large for the path.

11. **What are the limitations of one capture point?**  
    It only shows packets visible at that interface and capture time. It cannot independently prove what happened on unobserved links, and offload or capture filters may affect packet representation.

12. **How does IPv6 differ?**  
    IPv6 routers do not fragment forwarded packets. They return ICMPv6 Packet Too Big, and the source adapts packet size. Source fragmentation, if needed, uses the IPv6 Fragment extension header.

## 4. Evidence matrix

| Claim | Evidence type | Status |
|---|---|---|
| 1500-byte client link and 1200-byte routed link are specified in the lab | Lab configuration in the procedure | Documented configuration, not live state |
| 1100-byte ICMP payload normally yields 1128-byte IPv4 packet with standard headers | Header arithmetic | Calculated expectation |
| 1400-byte ICMP payload normally yields 1428-byte IPv4 packet with standard headers | Header arithmetic | Calculated expectation |
| DF prevents router fragmentation | IPv4 protocol specification | Supported by RFC 791 |
| Type 3 Code 4 reports fragmentation needed | IPv4 PMTU specification | Supported by RFC 1191 |
| Fragment offset uses eight-byte units and MF indicates more fragments | IPv4 protocol specification | Supported by RFC 791 |
| IPv6 routers do not fragment forwarded packets | IPv6 specification and PMTU procedure | Supported by RFC 8200 and RFC 8201 |
| Actual ping response, ICMP fields, fragment count, and packet lengths | User lab execution | Not collected |
| Actual TShark report and capture files | User lab execution | Not collected |

## 5. Limitations

This is a standards-based desk analysis. It does not establish that the proposed namespaces can be created on a particular host, that the host's ping implementation supports the requested modes, or that the expected ICMP messages and fragments were observed. It also does not validate a live PMTU implementation or a real network path.

The calculated packet sizes assume a standard 20-byte IPv4 header and 8-byte ICMP header. Actual packet lengths must be read from the capture, especially if options or other encapsulation are present.

## 6. Follow-up evidence required for live completion

After running the companion lab, add only actual observations:

- Tool and kernel versions.
- Namespace addresses, routes, and interface MTUs.
- Baseline ping result.
- DF-set ping output and any observed ICMP Type 3 Code 4 fields.
- DF-clear ping output and server-side fragment offsets and MF flags.
- TShark output correlated with Wireshark frame numbers.
- Cleanup verification.

Do not fill these fields with expected values.

## 7. Primary references

1. RFC 791 - Internet Protocol: https://www.rfc-editor.org/rfc/rfc791
2. RFC 1191 - Path MTU Discovery: https://www.rfc-editor.org/rfc/rfc1191
3. RFC 8200 - Internet Protocol, Version 6 (IPv6) Specification: https://www.rfc-editor.org/rfc/rfc8200
4. RFC 8201 - Path MTU Discovery for IP version 6: https://www.rfc-editor.org/rfc/rfc8201

---

**Research standard:** Protocol analysis is complete for this write-up. Live lab execution and packet evidence remain outstanding. No user-device output, packet capture, or measured result is claimed.
