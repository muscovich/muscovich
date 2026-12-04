# DHCP DORA Packet Analysis

**Level:** Intermediate | **Estimated time:** 35-45 minutes
**Status:** Procedure and analysis questions prepared; no live capture or client lease evidence is included.

## Objective

Explain how an IPv4 DHCP client obtains a lease and identify the Discover, Offer, Request, and Acknowledgement messages in an authorised packet capture.

## Safe scope

Use a lab VM or a network you own or are explicitly authorised to observe. Do not force lease renewal on a shared network or capture other users' traffic. Prefer a private VM network. Do not publish client identifiers, MAC addresses, assigned addresses, or other identifying data.

## Concepts

- DHCP uses UDP ports 67 (server) and 68 (client).
- DORA describes the common Discover, Offer, Request, Acknowledgement sequence.
- A client without a configured address may use broadcast at the beginning of discovery.
- DHCP options communicate parameters such as subnet mask, router, DNS servers, lease time, and server identifier.
- A DHCP relay can forward client messages between subnets.
- Not every lease renewal follows the initial four-message broadcast sequence.

## Required tools

- Wireshark or tcpdump
- A lab VM or authorised test network
- Optional: ip address, ip route, resolvectl

## Procedure

1. Record the lab OS, interface, and whether the client already has a lease.
2. Start a capture on the lab interface with capture filter `udp port 67 or udp port 68`.
3. Use a fresh disposable VM or observe its normal initial network setup. Do not force changes on a shared network.
4. Stop the capture after the client has completed its ordinary configuration.
5. Apply the Wireshark display filter `dhcp` (older versions may label the protocol BOOTP).
6. Identify any Discover, Offer, Request, and ACK messages. Do not assume all four will appear in a capture started mid-session.
7. For each visible message, record frame number, source/destination, transaction ID, message type, and relevant options.
8. Compare the lease parameters with the local interface and route configuration, redacting addresses before publication.

## Observation worksheet

| Message | Frame | Transaction ID | Message type | Relevant options |
|---|---|---|---|---|
| Discover | Not collected | | | |
| Offer | Not collected | | | |
| Request | Not collected | | | |
| ACK | Not collected | | | |

## Interpretation notes

The transaction ID helps associate a client's request with server replies. The server identifier option identifies the DHCP server selected by the client. The router and DNS options describe configuration offered to the client; they do not prove that those services are reachable. A capture that begins after configuration may show no DORA exchange.

## Questions

1. Why does a DHCP client initially use broadcast?
2. What does the transaction ID help correlate?
3. Why is an Offer not the same as a completed lease?
4. What is the purpose of the server identifier option?
5. How can a DHCP relay change the packet's path?
6. Why might a capture show a renewal without the full DORA sequence?

## Expected learning outcomes

You should be able to identify DHCP message types, explain the role of common options, distinguish lease configuration from actual connectivity, and describe capture-timing limitations.

## Result status

No packet capture, lease assignment, transaction ID, or client configuration was supplied. All worksheet fields remain uncollected.

## References

- RFC 2131 - Dynamic Host Configuration Protocol: https://www.rfc-editor.org/rfc/rfc2131
- RFC 2132 - DHCP Options and BOOTP Vendor Extensions: https://www.rfc-editor.org/rfc/rfc2132
- Wireshark DHCP display filter reference: https://www.wireshark.org/docs/dfref/d/dhcp.html
