# Zeek conn.log - Reading Notes

**Entry type:** Defensive telemetry study notes  
**Evidence status:** No Zeek logs were generated or analyzed.

## Purpose of conn.log
Zeek's connection log summarizes observed network conversations. Typical fields include connection identifiers, origin and responder addresses and ports, transport protocol, duration, byte and packet counts, connection state, and service identification when available.

A Zeek connection record is an interpretation produced by the sensor and its protocol analyzers. It is not a complete substitute for the original packet capture.

## Interpretation cautions
- A connection state label should be interpreted using Zeek's documented semantics.
- Missing service identification does not prove traffic is malicious or unknown to every sensor.
- Byte counts depend on what the sensor observed.
- Sensor placement and packet loss affect completeness.

## Questions
1. What does the uid correlate?
2. How do origin and responder differ from client/server assumptions?
3. What can conn_state tell an analyst?
4. Which details require the original PCAP for confirmation?

## References
- Zeek conn.log: https://docs.zeek.org/en/current/logs/conn.html
- Zeek logging framework: https://docs.zeek.org/en/current/frameworks/logging.html
- Zeek connection script reference: https://docs.zeek.org/en/current/scripts/base/protocols/conn/main.zeek.html
