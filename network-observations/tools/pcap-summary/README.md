# PCAP SUMMARY

A small standard-library Python utility that reads classic PCAP files and counts basic packet types.

## Supported input

- Classic PCAP files with microsecond or nanosecond timestamps.
- Ethernet link-layer captures.
- IPv4 packets.
- TCP, UDP, and ICMP protocol counts.

PCAPNG, IPv6 protocol decoding, VLAN tag decoding, reassembly, and application protocol parsing are not currently supported by the base parser.

## Usage

Basic summary:

```bash
python pcap_summary.py capture.pcap
```

Extended, privacy-conscious summary:

```bash
python pcap_summary_details.py capture.pcap
python pcap_summary_details.py capture.pcap --json
```

The extended utility adds:
- IPv4, IPv6, and other Ethernet frame counts.
- Pseudonymized IPv4 endpoint packet counts.
- Directional endpoint-pair counts.
- TCP SYN, FIN, and RST flag counts.

Endpoint labels are assigned in first-seen order for each file. Raw IP addresses, transport ports, and packet payloads are omitted from the extended summary. IPv6 endpoints are not decoded.

## Tests

Run both parser and detail-summary regression tests from this directory:

```bash
python -m unittest -v
```

The tests use synthetic PCAP byte sequences and do not perform network capture.

## Privacy

A packet capture can contain personal information, internal addresses, cookies, tokens, and other sensitive material. Use captures from your own lab and review them before sharing. These tools analyse local files and do not transmit data.

The detail summary pseudonymizes IPv4 endpoints, but aggregate endpoint relationships can still reveal behavioural information. Review output before publication.

## Limitations

These are educational parsers, not replacements for Wireshark, TShark, or a forensic packet-analysis suite. The base parser supports classic PCAP, Ethernet, and IPv4 protocol classification. The detail utility adds limited endpoint and TCP flag summaries but does not support PCAPNG, VLAN decoding, IPv6 endpoint decoding, IP reassembly, TCP retransmission detection, transport ports, or application-layer parsing.
