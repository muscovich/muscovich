# PCAP Timestamps and Capture Metadata - Notes

**Entry type:** Packet-analysis methodology notes  
**Evidence status:** No capture file was inspected.

## Why metadata matters
A packet capture's interpretation depends on capture interface, link-layer type, timestamp precision, snap length, capture filter, dropped-packet counters, and sensor placement. These properties define what the file can support as evidence.

Packet timestamps can be affected by host clock accuracy, timestamp source, buffering, and capture tooling. Comparing timestamps from multiple sensors requires clock context and synchronization quality.

## Analyst checklist
Before interpreting a PCAP, record:
- File hash and file size
- Capture start and end times
- Capture interface or sensor
- Link-layer type
- Snap length
- Capture filter, if known
- Timestamp precision and timezone context
- Dropped-packet statistics, if available
- Whether the capture is complete or an excerpt

A PCAP does not necessarily include all packets seen by an endpoint or network. A capture filter may have excluded traffic before writing.

## Questions
1. What is the difference between snap length and MTU?
2. Why can a packet be truncated in a capture?
3. What metadata helps explain missing packets?
4. Why should a file hash be recorded before analysis?

## References
- PCAP savefile format: https://www.tcpdump.org/manpages/pcap-savefile.5.html
- Wireshark User's Guide: https://www.wireshark.org/docs/wsug_html_chunked/
- capinfos manual: https://www.wireshark.org/docs/man-pages/capinfos.html
