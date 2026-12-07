# Zeek

## Purpose
Zeek is a network security monitoring platform that converts observed traffic into structured protocol logs. It is useful for understanding connections and application activity without manually inspecting every packet.

## Defensive uses
- Summarise connection metadata from an authorised PCAP.
- Review DNS, HTTP, TLS, and connection logs.
- Develop a baseline of expected lab traffic.
- Correlate network observations with endpoint or firewall records.

## Safe starting point
Analyse a provided sample capture offline in a clean working directory:
```bash
zeek -r sample.pcap
```
Inspect generated logs such as `conn.log`, `dns.log`, and `http.log` when the relevant protocols are present. Record the Zeek version and input capture provenance.

## Official resources
- Documentation: https://docs.zeek.org/
- Quickstart: https://docs.zeek.org/en/current/quickstart.html
- Project: https://zeek.org/

## Limitations
Zeek logs depend on what was visible in the capture and which protocol analysers could interpret it. Encrypted application content is not automatically available.
