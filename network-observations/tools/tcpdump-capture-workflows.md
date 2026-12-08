# tcpdump Capture Workflow Reference

**Purpose:** Record repeatable, narrow packet-capture workflows for authorised troubleshooting.

## Safe capture scope

Capture only on a local system or interface you own or are explicitly authorised to monitor. Prefer a short time window and a narrow capture filter. Do not collect unrelated users' traffic. Do not publish raw captures without checking for personal data, credentials, tokens, cookies, internal names, and payloads.

## Identify interfaces

```bash
tcpdump --version
ip -br link
sudo tcpdump -D
```

On Windows, tcpdump may not be installed; use Wireshark/Npcap or an authorised Linux VM instead.

## Capture a short DNS sample

```bash
sudo tcpdump -i IFACE -nn -s 0 -c 30 -w dns-sample.pcap 'port 53'
```

- `-i IFACE`: select the interface explicitly.
- `-nn`: disable address and service-name resolution.
- `-s 0`: request the full packet snapshot length.
- `-c 30`: stop after 30 packets.
- `-w`: write packets to a file for later review.
- `port 53`: capture filter for traffic using the conventional DNS port.

DNS over TLS and DNS over HTTPS do not use ordinary plaintext DNS port 53 in the same way. A port-53 capture is not a complete inventory of DNS activity.

## Capture ICMPv6 only

```bash
sudo tcpdump -i IFACE -nn -vv -c 40 'icmp6'
```

This is useful for observing ICMPv6 control and diagnostic messages. The capture filter is not a substitute for checking the decoded ICMPv6 type and code.

## Read an existing capture

```bash
tcpdump -nn -tttt -vv -r dns-sample.pcap
```

- `-r` reads a saved capture.
- `-tttt` prints human-readable timestamps.
- `-vv` increases protocol detail.
- `-nn` avoids reverse lookups.

## Capture-drop counters

When stopping a capture with Ctrl-C, tcpdump commonly reports packets captured, packets received by filter, and packets dropped by kernel. The exact counters depend on platform and capture backend. Record them; a non-zero drop count limits completeness.

## Common errors

- **Unknown interface:** use `tcpdump -D` and select an interface actually present.
- **Permission denied:** live packet capture usually requires elevated privileges or configured capture capabilities. Use an authorised administrator-approved environment; do not attempt to bypass managed-device restrictions.
- **Empty capture:** confirm interface, filter, and traffic timing.
- **Unexpectedly large file:** stop promptly and narrow the filter or packet count.

## Evidence worksheet

```text
OS and kernel:
tcpdump version:
Interface:
Capture filter:
Start/stop time:
Packets captured:
Packets received by filter:
Packets dropped:
Capture format:
Redaction review:
Limitations:
```

## References

- tcpdump manual: https://www.tcpdump.org/manpages/tcpdump.1.html
- libpcap filter syntax: https://www.tcpdump.org/manpages/pcap-filter.7.html
- Linux capabilities manual: https://man7.org/linux/man-pages/man7/capabilities.7.html

**Evidence boundary:** This reference describes capture procedures. It does not claim that a capture was run on the user's device.
