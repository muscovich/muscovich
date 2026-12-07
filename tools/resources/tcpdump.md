# tcpdump

## Purpose
tcpdump is a command-line packet capture and inspection utility. It uses capture filters to limit which packets are collected or displayed.

## Defensive uses
- Verify whether a local service exchanges traffic.
- Capture loopback traffic for a controlled test.
- Check DNS, TCP, UDP, and ICMP behaviour in an authorised lab.
- Create PCAP files for later offline analysis.

## Safe starting point
Inspect only loopback traffic:
```bash
sudo tcpdump -i lo -nn -c 20 'tcp port 8000'
```
Here `-i` selects the interface, `-nn` disables name and service resolution, and `-c` limits the packet count. Use `-w` to save a capture and `-r` to read one later.

## Official resources
- Manual: https://www.tcpdump.org/manpages/tcpdump.1.html
- Project: https://www.tcpdump.org/

## Limitations
Captures may contain sensitive payloads. Keep test traffic synthetic, restrict file permissions, and inspect/redact captures before sharing. Capture filters use a different syntax from Wireshark display filters.
