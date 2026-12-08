# Wireshark Display Filter Reference

**Purpose:** A compact reference for narrowing an authorised packet capture during protocol analysis.

Display filters control which decoded packets are shown. They do not change the original capture file. Capture filters, by contrast, limit what is recorded in the first place.

## General workflow

1. Open a capture you own or are authorised to analyse.
2. Record the Wireshark version and capture source.
3. Apply one filter at a time.
4. Select a packet and expand the relevant protocol layer.
5. Record the frame number and fields supporting each interpretation.
6. Redact addresses and identifiers before publishing notes.

## Useful filters

| Investigation | Display filter |
|---|---|
| DNS | `dns` |
| DNS queries | `dns.flags.response == 0` |
| DNS responses | `dns.flags.response == 1` |
| TCP | `tcp` |
| TCP SYN without ACK | `tcp.flags.syn == 1 && tcp.flags.ack == 0` |
| TCP retransmission analysis label | `tcp.analysis.retransmission` |
| Duplicate ACK analysis label | `tcp.analysis.duplicate_ack` |
| HTTP | `http` |
| TLS handshake messages | `tls.handshake` |
| ICMPv4 | `icmp` |
| ICMPv6 | `icmpv6` |
| IPv6 Neighbor Solicitation | `icmpv6.type == 135` |
| IPv6 Neighbor Advertisement | `icmpv6.type == 136` |
| IPv4 fragmentation | `ip.flags.mf == 1 || ip.frag_offset > 0` |

## Combine filters

Use parentheses to make the intended logic explicit:

```text
dns && (ip.src == 192.0.2.10 || ip.dst == 192.0.2.10)
```

The address above is reserved for documentation examples. Replace it only with an authorised, appropriately redacted lab value.

Filter one TCP stream:

```text
tcp.stream eq 0
```

Replace 0 with the stream number identified in the capture.

## Interpret carefully

- A filter returning no packets means no decoded packet matched that expression in this capture.
- Wireshark's TCP analysis labels are derived from the packet history visible to the analyser. They are not proof of the physical cause of loss.
- Encrypted TLS application data is not equivalent to readable HTTP content.
- A packet capture only represents the interface, direction, time window, and snap length observed.

## Troubleshooting

- **Red filter bar:** check field spelling and syntax for the installed Wireshark version.
- **No packets:** remove part of the expression and test a simpler filter.
- **Wrong protocol layer:** expand the packet tree and confirm the protocol is decoded as expected.
- **IPv4/IPv6 mismatch:** use the appropriate address fields for the packet family.

## Evidence worksheet

```text
Wireshark version:
Capture source:
Filter:
Packets displayed:
Frame numbers inspected:
Fields recorded:
Interpretation:
Known visibility limitations:
Redaction performed:
```

## References

- Display filter manual: https://www.wireshark.org/docs/man-pages/wireshark-filter.html
- Display filter reference: https://www.wireshark.org/docs/dfref/
- Wireshark User's Guide: https://www.wireshark.org/docs/wsug_html_chunked/

**Evidence boundary:** Filters are documented examples. No capture-specific result is claimed.
