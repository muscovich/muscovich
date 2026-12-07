# Suricata

## Purpose
Suricata is an open-source network threat detection engine supporting intrusion detection, network security monitoring, and (when deliberately configured) inline prevention.

## Defensive uses
- Inspect alerts generated from a sample PCAP.
- Learn how signatures describe observable network patterns.
- Review EVE JSON event output.
- Compare alerts with packet evidence to understand false positives and context.

## Safe starting point
Use offline PCAP mode with a known sample and a test configuration. Consult the current quickstart before running the engine. Keep any rule experiments local and avoid inline/IPS deployment on a production connection.

## Official resources
- User guide: https://docs.suricata.io/
- Project: https://suricata.io/
- Source repository: https://github.com/OISF/suricata

## Limitations
An alert is an indicator for investigation, not proof of compromise. Rule quality, sensor placement, capture loss, protocol visibility, and configuration all affect results.
