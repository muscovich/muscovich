# TShark Field Extraction Reference

**Purpose:** A command-line reference for extracting selected packet fields from an authorised capture. This is documentation, not evidence that a particular capture was analysed.

## Scope

Use only captures produced on systems you own, supplied training captures, or traffic you are explicitly authorised to inspect. Review output before sharing: IP addresses, DNS names, payloads, cookies, tokens, and user identifiers may be sensitive.

## Check the installation

```bash
tshark --version
tshark -G fields | head
```

On Windows, run these commands in PowerShell if TShark is installed and available in PATH. If it is not, use the Wireshark installation directory or the GUI.

## Inspect a capture

```bash
tshark -r capture.pcapng
tshark -r capture.pcapng -Y 'dns'
tshark -r capture.pcapng -Y 'tcp'
```

- `-r` reads a capture file; it does not start a live capture.
- `-Y` applies a Wireshark display filter.
- An empty result means no packets matched the filter in the selected file; it does not prove the protocol was absent from the network.

## Extract DNS fields

```bash
tshark -r capture.pcapng -Y 'dns' -T fields \
  -E header=y -E separator='|' \
  -e frame.number -e frame.time_relative \
  -e ip.src -e ip.dst -e dns.id \
  -e dns.flags.response -e dns.qry.name -e dns.a
```

Useful fields:

| Field | Meaning |
|---|---|
| frame.number | Frame number in this capture |
| frame.time_relative | Time relative to the first captured frame |
| dns.id | DNS transaction identifier |
| dns.flags.response | Query/response indicator |
| dns.qry.name | Queried domain name |
| dns.a | IPv4 address answer, when present |

IPv6 captures may require `ipv6.src` and `ipv6.dst` rather than the IPv4 fields.

## Extract TCP connection fields

```bash
tshark -r capture.pcapng -Y 'tcp' -T fields \
  -E header=y -E separator='|' \
  -e frame.number -e frame.time_relative \
  -e ip.src -e tcp.srcport -e ip.dst -e tcp.dstport \
  -e tcp.flags -e tcp.seq -e tcp.ack -e tcp.len
```

Sequence and acknowledgement values must be interpreted in the context of the stream and Wireshark's relative-sequence-number setting. Do not compare values from unrelated streams as if they share one sequence space.

## Export a narrow filter result

```bash
tshark -r capture.pcapng -Y 'icmpv6' -w icmpv6-only.pcapng
```

This writes matching packets to a separate capture. The resulting file can still contain sensitive metadata and must be reviewed before publication.

## Common errors

- **Unknown field:** check the installed version with `tshark -G fields`; field names can change.
- **No output:** confirm the file path, capture format, and display filter.
- **Permission error:** reading a local file normally does not require elevated privileges; live capture permissions are a separate issue.
- **Wrong IP fields:** use IPv6 field names for IPv6 traffic.

## Evidence worksheet

```text
TShark version:
Capture source and authorisation:
Capture format:
Command:
Display filter:
Fields extracted:
Rows returned:
Redaction performed:
Limitations:
```

## References

- TShark manual: https://www.wireshark.org/docs/man-pages/tshark.html
- Wireshark display filters: https://www.wireshark.org/docs/man-pages/wireshark-filter.html
- Wireshark field reference: https://www.wireshark.org/docs/dfref/

**Evidence boundary:** Commands and field descriptions are documented procedures. No user capture or live traffic result is claimed.
