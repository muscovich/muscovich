# IPv4 Path MTU Discovery and Fragmentation in Linux Network Namespaces

**Level:** Intermediate  
**Estimated time:** 40-55 minutes  
**Focus:** IPv4, ICMP, path MTU discovery, fragmentation, Linux routing, namespaces, packet analysis, Python tooling

**Status:** Reproducible lab procedure and analysis tool added. No live namespace experiment or packet capture is claimed by this commit. The available execution environment did not permit namespace creation; see the execution boundary below.

## 1. Objective

Build a three-namespace IPv4 path with a router whose outgoing interface has a smaller MTU. Compare a packet that fits the path MTU, an oversized packet with IPv4 Don't Fragment (DF) set, and the same oversized packet when fragmentation is permitted.

Correlate ping output, ICMP messages, IPv4 fragment fields, route information, and a small Python/TShark report.

## 2. Research question

When an IPv4 packet is larger than a router's outgoing-interface MTU, how do the DF bit and ICMP Destination Unreachable - Fragmentation Needed affect delivery, and what packet evidence distinguishes the outcomes?

## 3. Concepts

- Interface MTU versus path MTU
- IPv4 total length and header length
- IPv4 Don't Fragment (DF) and More Fragments (MF) flags
- Fragment offset and reassembly
- ICMPv4 Type 3, Code 4
- Path MTU Discovery (PMTUD)
- Router forwarding and interface MTUs
- Capture-point limitations
- Correlation of application output and packet evidence

A common Ethernet MTU is 1500 bytes, but this lab deliberately configures one routed link to 1200 bytes. MTU applies to the IP packet, not just its application payload. With a typical 20-byte IPv4 header and 8-byte ICMP header, a 1100-byte ping payload normally produces a 1128-byte IPv4 packet. Record actual packet lengths rather than assuming those header sizes in every environment.

## 4. Safe scope

Use a Linux VM or Linux system you own and are authorised to administer. All three namespaces and all addresses are local to the lab. No default route, NAT, bridge to the host LAN, or external connectivity is configured.

The forwarding sysctl is changed only inside the disposable router namespace. Deleting that namespace removes its namespace-scoped network state. Do not substitute real interface names or apply these commands to a production host.

## 5. Required tools

- Linux kernel with network namespace support
- iproute2 (ip)
- ping from iputils, with -M support
- tcpdump
- Python 3.9 or later
- TShark for the Python summary utility
- Optional: Wireshark GUI

Check availability:

~~~bash
uname -a
ip -V
ping -V
tcpdump --version
python3 --version
tshark --version
~~~

If tcpdump or TShark is missing, record that fact. Do not install software automatically on a managed or restricted system. The topology and ping comparison can still be studied, but packet-capture and Python summary tasks will remain incomplete.

## 6. Topology

~~~text
pmtu-client                         pmtu-router                         pmtu-server
c0: 10.250.1.2/24                   r0: 10.250.1.1/24                   s0: 10.250.2.2/24
MTU 1500                            MTU 1500                            MTU 1200
       ---------------------------->
                                    r1: 10.250.2.1/24
                                    MTU 1200
~~~

The client sends to the server through the router. The router's server-facing interface and the server interface both use MTU 1200. The client-facing link remains at MTU 1500.

## 7. Tasks

### Task 1 - Record the environment and check namespace names

**Purpose:** Establish the actual environment and avoid colliding with existing namespaces.

Run in a normal Linux terminal:

~~~bash
uname -a
ip -V
ping -V
tcpdump --version
python3 --version
tshark --version
ip netns list
~~~

Record the distribution/version, kernel, tool versions, and current namespace list.

The lab uses the exact namespace names pmtu-client, pmtu-router, and pmtu-server. If any already exists, do not delete it. Choose three new names and replace the names consistently in every command.

**Expected behaviour:** The tools report versions. The namespace list may be empty or contain unrelated namespaces.

**Interpretation:** A missing command or unavailable namespace capability is an environment limitation, not a failed networking result.

**Common errors:** ip netns may be unavailable in restricted containers. ping -M is an iputils feature and may differ in BusyBox implementations. TShark may not be installed on a managed workstation.

**Evidence to record:** Actual version output, namespace names, and any unavailable dependency. Do not publish host-specific identifiers unless necessary.

### Task 2 - Build the three-namespace topology

**Purpose:** Create a client, forwarding router, and server with a deliberately smaller router egress MTU. This keeps the experiment isolated from physical interfaces.

Run this block in the host terminal. It requires normal administrative permission:

~~~bash
sudo ip netns add pmtu-client
sudo ip netns add pmtu-router
sudo ip netns add pmtu-server

sudo ip link add c0 type veth peer name r0
sudo ip link set c0 netns pmtu-client
sudo ip link set r0 netns pmtu-router

sudo ip link add r1 type veth peer name s0
sudo ip link set r1 netns pmtu-router
sudo ip link set s0 netns pmtu-server

sudo ip -n pmtu-client link set lo up
sudo ip -n pmtu-router link set lo up
sudo ip -n pmtu-server link set lo up

sudo ip -n pmtu-client addr add 10.250.1.2/24 dev c0
sudo ip -n pmtu-router addr add 10.250.1.1/24 dev r0
sudo ip -n pmtu-router addr add 10.250.2.1/24 dev r1
sudo ip -n pmtu-server addr add 10.250.2.2/24 dev s0

sudo ip -n pmtu-router link set r1 mtu 1200
sudo ip -n pmtu-server link set s0 mtu 1200

sudo ip -n pmtu-client link set c0 up
sudo ip -n pmtu-router link set r0 up
sudo ip -n pmtu-router link set r1 up
sudo ip -n pmtu-server link set s0 up

sudo ip -n pmtu-client route add 10.250.2.0/24 via 10.250.1.1
sudo ip -n pmtu-server route add 10.250.1.0/24 via 10.250.2.1

sudo ip netns exec pmtu-router sysctl -w net.ipv4.ip_forward=1
~~~

What the commands do:

- ip netns add creates separate network stacks.
- ip link add with type veth creates a connected virtual Ethernet pair.
- ip link set ... netns moves one endpoint into a namespace.
- ip -n NAME runs an iproute2 operation in that namespace.
- addr add assigns an IPv4 address.
- link set ... mtu 1200 changes the MTU only on the selected lab interface.
- route add gives the client and server a route through the router.
- net.ipv4.ip_forward=1 enables IPv4 forwarding only inside the router namespace.

Inspect all three namespaces:

~~~bash
sudo ip -n pmtu-client -br addr
sudo ip -n pmtu-client route
sudo ip -n pmtu-router -br addr
sudo ip -n pmtu-router route
sudo ip -n pmtu-server -br addr
sudo ip -n pmtu-server route
sudo ip netns exec pmtu-router sysctl net.ipv4.ip_forward
~~~

**Expected behaviour:** The client and router-left interfaces use MTU 1500. The router-right and server interfaces use MTU 1200. The router has two connected routes and forwarding is set to 1.

**Interpretation:** The client can emit a packet larger than 1200 bytes onto its 1500-byte first link. The router then has to decide what to do when forwarding it onto the 1200-byte second link.

**Common errors and safe alternatives:**
- Operation not permitted usually means the environment lacks the required network administration capability. Stop; do not attempt to bypass the restriction.
- File exists means a namespace or interface name is already in use. Inspect the exact lab names and choose fresh names.
- If a command fails partway through, use Task 7 cleanup for only the three lab namespace names before retrying.
- Do not run ip link delete against an interface on the host. The lab interfaces should be moved into the named namespaces.

**Evidence to record:** Address/interface summaries, MTU values, routes, and router forwarding value.

### Task 3 - Verify ordinary routed connectivity

**Purpose:** Prove that the topology works before testing oversized packets. This prevents a route or forwarding problem from being misdiagnosed as a PMTU issue.

Run:

~~~bash
sudo ip netns exec pmtu-client ping -n -c 3 -W 1 10.250.2.2
sudo ip -n pmtu-client route get 10.250.2.2
~~~

The -n option avoids reverse DNS lookups, -c 3 sends three probes, and -W 1 sets a one-second reply timeout.

**Expected behaviour:** The small default ping should receive replies. The route lookup should show the next hop as 10.250.1.1 through c0.

**Interpretation:** If this fails, investigate namespace addresses, link state, routes, and router forwarding before proceeding. Do not interpret a failed baseline as PMTU evidence.

**Common errors:** Check that all four veth interfaces are up. Check that the server route points back through 10.250.2.1. If the namespace cannot resolve the route, inspect the exact route table rather than adding a default route.

**Evidence to record:** Ping packet loss and RTT, route lookup output, and any errors.

### Task 4 - Compare packets below and above the path MTU with DF set

**Purpose:** Observe the difference between a packet that fits the 1200-byte egress MTU and one that does not when IPv4 fragmentation is prohibited.

Start a capture on the client interface in a second terminal:

~~~bash
sudo ip netns exec pmtu-client tcpdump -i c0 -nn -s 0 -U -w /tmp/pmtu-client.pcap 'icmp'
~~~

The capture is restricted to ICMP on the lab client interface. -nn prevents name and service lookups, -s 0 requests the full packet, -U flushes packets promptly, and -w writes a PCAP file.

With the capture running, return to the first terminal and run the small DF probe:

~~~bash
sudo ip netns exec pmtu-client ping -n -M do -s 1100 -c 2 -W 2 10.250.2.2
~~~

Then run the oversized DF probe:

~~~bash
sudo ip netns exec pmtu-client ping -n -M do -s 1400 -c 1 -W 2 10.250.2.2
~~~

Option meanings:
- -M do requests PMTU discovery and sets DF on the IPv4 packet.
- -s sets the ICMP echo payload size, not the total IP packet length.
- -c sets the number of probes.
- -W sets the reply wait.

Stop tcpdump with Ctrl+C after both tests.

Read the capture:

~~~bash
tcpdump -nn -vv -r /tmp/pmtu-client.pcap
~~~

In Wireshark, open /tmp/pmtu-client.pcap and apply:

~~~text
icmp.type == 3 && icmp.code == 4
~~~

This selects ICMPv4 Destination Unreachable, Code 4: fragmentation needed and DF set.

Also inspect all ICMP:

~~~text
icmp
~~~

Select the Type 3 Code 4 packet and expand the ICMP section. Record the next-hop MTU field if present.

**Expected behaviour:**
- The 1100-byte payload should fit the 1200-byte path MTU and normally receive an echo reply.
- The 1400-byte payload with DF set should not be fragmented by the router. The router should normally return ICMP Type 3 Code 4, advertising the constraining next-hop MTU.
- Depending on the kernel and PMTU cache, the error may be reported by ping as a fragmentation-needed message or a local message-too-long error after the path information is learned.

**Interpretation:** ICMP Type 3 Code 4 is feedback that the packet could not be forwarded without fragmentation. It is not an application-layer error. The advertised MTU is evidence about the constraining next hop, not a measurement of every link in a wider network.

**Common errors and safe alternatives:**
- If the large probe times out, check the router egress MTU and forwarding setting. Do not assume the ICMP error was generated.
- If the error is not visible, confirm the capture started before the probe and inspect all ICMP packets.
- Some ping implementations do not support -M do. Record the implementation and stop this comparison rather than silently changing the test semantics.

**Evidence to record:** Both ping outputs, packet lengths, DF flag, ICMP type/code, advertised MTU, and capture filename.

### Task 5 - Permit fragmentation and inspect server-side packets

**Purpose:** Compare the DF test with a packet that may be fragmented by the router.

Start a second capture in another terminal:

~~~bash
sudo ip netns exec pmtu-server tcpdump -i s0 -nn -s 0 -U -w /tmp/pmtu-server.pcap 'ip proto 1'
~~~

This captures IPv4 packets whose protocol field is ICMP. The filter can include non-initial fragments because the IPv4 protocol field remains ICMP even when a fragment does not contain the ICMP header.

Run from the client namespace:

~~~bash
sudo ip netns exec pmtu-client ping -n -M dont -s 1400 -c 1 -W 2 10.250.2.2
~~~

Here -M dont disables PMTU discovery for this probe and permits IPv4 fragmentation. The router may split the oversized datagram to fit its 1200-byte egress MTU.

Stop the server capture with Ctrl+C. Read it:

~~~bash
tcpdump -nn -vv -r /tmp/pmtu-server.pcap
~~~

In Wireshark, use:

~~~text
ip.flags.mf == 1 || ip.frag_offset > 0
~~~

Then inspect:

~~~text
ip.flags.df == 1
~~~

**Expected behaviour:** The ping should normally succeed. The server-side capture should show multiple IPv4 fragments for the oversized echo request. The first fragment contains the ICMP header; later fragments are identified by a non-zero fragment offset. The MF flag is set on fragments that indicate more fragments follow.

**Interpretation:** Fragmentation preserves one original IPv4 datagram across multiple IP packets. The destination host reassembles fragments before delivering the ICMP message to the local protocol handler. A capture at the server interface can show fragments before IP reassembly.

**Common errors and safe alternatives:**
- If the ping succeeds but the capture is empty, check that tcpdump was running on s0 before the probe.
- If no fragments appear, inspect the actual DF flag on the request and verify the router egress MTU.
- Do not infer exact fragment count or sizes in advance. They depend on header sizes and MTU.

**Evidence to record:** Ping result, number of captured fragments, IP total length per fragment, MF flag, fragment offset, and whether the server replied.

### Task 6 - Summarise packet evidence with Python

**Purpose:** Extract selected packet fields from the PCAP through TShark. The script does not replace manual packet inspection or establish conclusions by itself.

From the repository root, run:

~~~bash
python3 -m py_compile network-observations/tools/pmtu-summary.py
python3 network-observations/tools/pmtu-summary.py /tmp/pmtu-client.pcap
python3 network-observations/tools/pmtu-summary.py /tmp/pmtu-server.pcap
~~~

The script uses only the Python standard library and invokes the installed tshark executable. It reports frame number, source/destination addresses, IP length, DF/MF flags, fragment offset, and ICMP type/code for matching packets.

If TShark reports an unknown field on an older version, record the version and error. You can still inspect the same fields manually in Wireshark. Do not edit the capture to force an expected result.

**Expected behaviour:** The client report should include the ICMP error if it was captured. The server report should include fragment rows if fragmentation occurred and the capture filter retained them.

**Interpretation:** The Python report is a compact index into the capture. Use the frame number to inspect the packet in Wireshark and confirm the field interpretation. A blank ICMP type/code on a non-initial fragment is expected because that fragment does not contain the ICMP header.

**Evidence to record:** Python version, TShark version, exact command, script output, and any field compatibility error.

### Task 7 - Clean up the isolated lab

**Purpose:** Remove only the namespaces created for this exercise.

Stop all ping and tcpdump processes with Ctrl+C. Then run:

~~~bash
sudo ip netns del pmtu-client
sudo ip netns del pmtu-router
sudo ip netns del pmtu-server
~~~

Verify:

~~~bash
ip netns list
ip -br link
~~~

The three lab namespaces should no longer appear. The veth interfaces should have been destroyed with their namespaces.

The captures remain in /tmp unless you remove them. Review them before sharing. Delete only the exact lab files if no longer needed:

~~~bash
rm -f /tmp/pmtu-client.pcap /tmp/pmtu-server.pcap
~~~

If namespace deletion reports that it is busy, inspect processes with sudo ip netns pids pmtu-client (and the other exact lab names), stop only the lab processes, and retry.

**Evidence to record:** Namespace list after cleanup, whether any lab processes remained, and whether PCAP files were retained or deleted.

## 8. Wireshark display filters

| Purpose | Display filter |
|---|---|
| All ICMPv4 | icmp |
| Fragmentation needed | icmp.type == 3 && icmp.code == 4 |
| IPv4 packets with MF set or non-zero offset | ip.flags.mf == 1 || ip.frag_offset > 0 |
| IPv4 packets with DF set | ip.flags.df == 1 |
| Echo requests and replies | icmp.type == 8 || icmp.type == 0 |

## 9. Observation worksheet

### Environment

| Field | Actual value |
|---|---|
| Distribution/version | |
| Kernel | |
| iproute2 | |
| ping implementation/version | |
| tcpdump | |
| Python | |
| TShark/Wireshark | |
| Date/time and timezone | |

### Topology

| Interface | Namespace | Address | MTU |
|---|---|---|---|
| c0 | pmtu-client | 10.250.1.2/24 | |
| r0 | pmtu-router | 10.250.1.1/24 | |
| r1 | pmtu-router | 10.250.2.1/24 | |
| s0 | pmtu-server | 10.250.2.2/24 | |

### Probe comparison

| Test | Payload size | DF mode | Ping result | ICMP result | Packet/fragment evidence |
|---|---:|---|---|---|---|
| Small packet | 1100 | do | | | |
| Oversized packet | 1400 | do | | | |
| Oversized packet | 1400 | dont | | | |

### Packet details

| Field | Actual observation |
|---|---|
| ICMP Type | |
| ICMP Code | |
| Advertised next-hop MTU | |
| IPv4 total length(s) | |
| DF flag | |
| MF flag(s) | |
| Fragment offset(s) | |
| Number of server-side fragments | |
| Capture filenames | |

## 10. Analysis questions

1. Why can the client send a 1400-byte ICMP payload onto the first link even though the path contains a 1200-byte link?
2. What is the difference between interface MTU and path MTU?
3. Why does the router return ICMP Type 3 Code 4 when DF is set?
4. What does the advertised next-hop MTU represent?
5. Why is the ICMP Type 3 Code 4 message visible in the client capture but not necessarily in the server capture?
6. What does the MF flag indicate?
7. Why does the first fragment contain the ICMP header while later fragments may not?
8. Why must the destination reassemble fragments before passing the original datagram to ICMP?
9. Why should a successful ping -M dont test not be interpreted as evidence that PMTUD succeeded?
10. What could cause ICMP feedback to be missing, and why can that complicate PMTUD?
11. What are the limitations of drawing conclusions from a capture taken at only one point in the path?
12. How would IPv6 differ? Which node is responsible for fragmentation, and which ICMPv6 message reports a smaller path MTU?

## 11. Expected learning outcomes

After running the lab, the learner should be able to explain interface MTU versus path MTU, interpret IPv4 DF/MF/fragment-offset fields, identify ICMPv4 Type 3 Code 4, explain router behaviour when DF is set versus clear, correlate ping output with packet evidence, use Python and TShark for a compact packet summary, and state what a capture point can and cannot prove.

These are expected outcomes, not claims that the tests have been performed.

## 12. Limitations

Record any that apply:

- Namespace creation was not permitted.
- The router could not forward packets.
- The local ping implementation did not support the requested DF modes.
- ICMP feedback was absent or filtered.
- The route PMTU cache affected later probes.
- Capture started after a test packet.
- TShark field names differed by version.
- Only one side of the routed path was captured.
- The lab tested IPv4 only; it did not test IPv6 Packet Too Big behaviour.

Do not claim PMTUD succeeded or failed based only on ping output. Use the relevant ICMP and IPv4 fields to support the interpretation.

## 13. References

- RFC 1191 - Path MTU Discovery: https://www.rfc-editor.org/rfc/rfc1191
- RFC 792 - Internet Control Message Protocol: https://www.rfc-editor.org/rfc/rfc792
- RFC 8201 - Path MTU Discovery for IP version 6: https://www.rfc-editor.org/rfc/rfc8201
- Linux network namespaces manual: https://man7.org/linux/man-pages/man7/network_namespaces.7.html
- ip-netns manual: https://man7.org/linux/man-pages/man8/ip-netns.8.html
- ip-link manual: https://man7.org/linux/man-pages/man8/ip-link.8.html
- ip-route manual: https://man7.org/linux/man-pages/man8/ip-route.8.html
- iputils ping manual: https://man7.org/linux/man-pages/man8/ping.8.html
- tcpdump manual: https://www.tcpdump.org/manpages/tcpdump.1.html
- Wireshark IPv4 display filter reference: https://www.wireshark.org/docs/dfref/i/ip.html
- Wireshark ICMP display filter reference: https://www.wireshark.org/docs/dfref/i/icmp.html
- Python subprocess documentation: https://docs.python.org/3/library/subprocess.html

## 14. Execution boundary

This file is a reproducible procedure. It is not a completed live experiment. No packet capture, ping result, namespace topology, or measured MTU result is included.

A validation attempt in the assistant's isolated execution environment could not create a network namespace because the environment denied the required mount operation (mount --make-shared /run/netns failed: Operation not permitted). That environment limitation is not evidence about the user's computer. Run the lab in an authorised Linux VM before adding actual observations.
