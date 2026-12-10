# Zeek and Suricata Log Correlation Procedure

**Evidence level:** Procedure and desk analysis only. No Zeek logs, Suricata EVE JSON, or alert results are included.

## Purpose

Compare packet-level observations with network security telemetry generated from an authorised lab capture. The emphasis is on evidence alignment and false-positive reasoning.

## Safe scope

Use a PCAP captured from your own lab or a training PCAP you are authorized to inspect. Do not process captures containing other users' credentials or personal data.

## Procedure

1. Record tool versions:
   `zeek --version`
   `suricata --build-info`
   `tshark --version`
2. Run Zeek against the authorised PCAP in a disposable output directory.
3. Run Suricata in offline mode against the same PCAP using the local ruleset.
4. Compare:
   - Connection start/end times
   - 5-tuples
   - Protocol identification
   - Byte and packet counts
   - TCP state or termination indicators
   - Alerts and rule metadata
5. Use TShark to validate selected packet facts:
   `tshark -r capture.pcap -Y 'tcp or udp' -T fields -e frame.number -e ip.src -e ip.dst -e tcp.srcport -e tcp.dstport`
6. Document discrepancies. A Zeek connection record or Suricata alert is derived telemetry, not a substitute for packet review.

## Defensive interpretation

A Suricata alert may reflect a signature match, not confirmed compromise. Zeek protocol inference can be affected by missing packets, encryption, truncation, or capture point. Record the evidence chain for every conclusion.

## References

- Zeek documentation: https://docs.zeek.org/en/current/
- Suricata user guide: https://docs.suricata.io/en/latest/
- TShark man page: https://www.wireshark.org/docs/man-pages/tshark.html
- MITRE ATT&CK Network Service Scanning: https://attack.mitre.org/techniques/T1046/
