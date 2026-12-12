# Suricata EVE JSON - Reading Notes

**Entry type:** Defensive telemetry study notes  
**Evidence status:** No EVE JSON output or alert was generated.

## Overview
Suricata EVE output can represent alerts, anomalies, protocol metadata, flow records, DNS events, HTTP events, TLS events, and other structured observations. Event types depend on configuration, enabled protocol parsers, rules, and version.

An alert is the result of a rule or detection condition. It should be triaged with packet context, rule metadata, asset inventory, and expected application behavior. An alert does not automatically establish compromise.

## Fields and correlation
Analysts commonly correlate timestamp, flow ID, source/destination tuple, protocol, event type, and signature metadata. Flow IDs are sensor-local correlation aids and should not be assumed globally unique across independent sensors or time periods.

## Questions
1. How do alert and flow events differ?
2. What does flow_id correlate within one EVE stream?
3. Why can a rule alert be a false positive?
4. How can packet capture and EVE records complement each other?

## References
- Suricata EVE JSON: https://docs.suricata.io/en/latest/output/eve/eve-json-output.html
- Suricata rules: https://docs.suricata.io/en/latest/rules/
- Suricata configuration: https://docs.suricata.io/en/latest/configuration/suricata-yaml.html
