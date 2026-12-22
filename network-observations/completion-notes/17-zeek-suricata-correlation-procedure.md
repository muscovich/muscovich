# Zeek and Suricata Log Correlation Procedure

**Evidence level:** Procedure plus synthetic helper validation only. No Zeek logs, Suricata EVE JSON, or alert results from a sensor or live capture are included.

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

## Local aggregate helper

The repository now includes `tools/telemetry_summary.py` for summarising Zeek JSON connection logs and Suricata EVE JSON:

```bash
python tools/telemetry_summary.py --zeek-json conn.log --eve-json eve.json
```

The helper expects newline-delimited JSON objects. Zeek's TSV output is not supported by this helper. It reports aggregate protocol, connection-state, service, event-type, alert-severity, and alert-category counts. It deliberately omits timestamps, addresses, ports, UIDs, hostnames, signatures, and payloads. Missing fields are grouped as unknown.

Five automated tests and a CLI run against hand-authored synthetic JSONL fixtures passed in an isolated Linux container. The fixture-derived counts are documented in `tools/telemetry-summary-validation.md`. No Zeek or Suricata process was run, and no live capture was analysed.

The helper does not correlate individual records between the two products. A next step is to run both products offline against the same authorised training capture, then compare aggregate results and selected packet facts using TShark. Keep any record-level correlation in a controlled environment and redact identifiers before publication.

## Defensive interpretation

A Suricata alert may reflect a signature match, not confirmed compromise. Zeek protocol inference can be affected by missing packets, encryption, truncation, or capture point. Record the evidence chain for every conclusion.

## References

- Zeek documentation: https://docs.zeek.org/en/current/
- Suricata user guide: https://docs.suricata.io/en/latest/
- TShark man page: https://www.wireshark.org/docs/man-pages/tshark.html
- MITRE ATT&CK Network Service Scanning: https://attack.mitre.org/techniques/T1046/
