# Tools and technical references

A curated index of command-line utilities, network analysers, defensive monitoring platforms, and primary technical references used in independent systems and cybersecurity study.

The entries are reference notes, not claims that every tool has been installed, tested, or used. Each note describes a practical learning purpose, an authorised starting point, official documentation, and relevant limitations.

## Existing utility

- [File integrity utility](./file_integrity.py) - Python command-line utility for creating and verifying SHA-256 manifests.

## Network analysis and packet inspection

- [Wireshark](./resources/wireshark.md) - graphical packet and protocol analysis.
- [TShark](./resources/tshark.md) - command-line packet dissection and field extraction.
- [tcpdump](./resources/tcpdump.md) - command-line capture and BPF filtering.
- [Zeek](./resources/zeek.md) - network protocol metadata and security monitoring.
- [Suricata](./resources/suricata.md) - network threat detection and EVE event output.

## Endpoint visibility and defensive monitoring

- [osquery](./resources/osquery.md) - SQL-style operating-system inventory and inspection.
- [Microsoft Sysmon](./resources/sysmon.md) - Windows endpoint event telemetry.
- [Wazuh](./resources/wazuh.md) - endpoint monitoring, log analysis, and configuration assessment.
- [Velociraptor](./resources/velociraptor.md) - digital forensics and incident response collection concepts.

## Linux and command-line utilities

- [OpenSSL](./resources/openssl.md) - certificate inspection and cryptographic utilities.
- [curl](./resources/curl.md) - HTTP and TLS client-side troubleshooting.
- [jq](./resources/jq.md) - JSON filtering and log summarisation.
- [iproute2](./resources/iproute2.md) - Linux interface, route, neighbour, and socket inspection.
- [nftables](./resources/nftables.md) - Linux firewall ruleset inspection.
- [ethtool](./resources/ethtool.md) - network driver, link, and offload inspection.

## Standards, research, and security guidance

- [RFC Editor and IETF Datatracker](./resources/rfc-editor-and-ietf.md) - primary protocol specifications and standards status.
- [MITRE ATT&CK](./resources/mitre-attack.md) - adversary behaviour knowledge base for defensive mapping.
- [CISA advisories and KEV catalog](./resources/cisa-advisories-and-kev.md) - vulnerability advisories and known-exploited vulnerability prioritisation.
- [OWASP Cheat Sheet Series](./resources/owasp-cheat-sheets.md) - implementation-focused application security guidance.

## Research practice

- Use tools only on systems you own or are explicitly authorised to assess.
- Prefer supplied sample data, synthetic fixtures, loopback traffic, and isolated lab environments.
- Read the official documentation for the installed version; command options and fields can change.
- Record the exact tool version, input source, command or filter, and limitations.
- Treat alerts and tool output as evidence to investigate, not automatic proof of malicious activity.
- Do not publish credentials, tokens, personal data, private keys, or unredacted sensitive captures.
- Keep original evidence unchanged and document any derived or redacted copies.

This index is a starting point for further reading. It is not an endorsement of every configuration or a substitute for understanding the tool's security and privacy implications.
