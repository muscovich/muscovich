#!/usr/bin/env python3
"""Privacy-conscious endpoint and TCP-flag summary for classic Ethernet PCAP.

Uses the existing pcap_summary parser for file validation and protocol counts.
Only IPv4 endpoint identities are emitted, pseudonymized in first-seen order.
"""
from __future__ import annotations

import argparse
import json
import socket
import struct
from collections import Counter
from pathlib import Path

from pcap_summary import MAGIC_FORMATS, PcapError, parse_capture


def parse_details(path: Path) -> dict:
    frame_count, protocol_counts = parse_capture(path)
    endpoint_ids: dict[str, str] = {}
    endpoint_packets: Counter[str] = Counter()
    endpoint_pairs: Counter[str] = Counter()
    tcp_flags: Counter[str] = Counter()
    ip_versions: Counter[str] = Counter()

    def label(address: str) -> str:
        if address not in endpoint_ids:
            endpoint_ids[address] = f"endpoint-{len(endpoint_ids) + 1:02d}"
        return endpoint_ids[address]

    with path.open("rb") as capture:
        global_header = capture.read(24)
        byte_order = MAGIC_FORMATS[global_header[:4]]

        while True:
            record_header = capture.read(16)
            if not record_header:
                break
            if len(record_header) != 16:
                raise PcapError("Truncated packet record header.")

            _seconds, _fraction, included_len, _original_len = struct.unpack(
                byte_order + "IIII", record_header
            )
            packet = capture.read(included_len)
            if len(packet) != included_len:
                raise PcapError("Truncated packet data.")
            if len(packet) < 14:
                continue

            ether_type = struct.unpack("!H", packet[12:14])[0]
            if ether_type == 0x0800:
                ip_versions["IPv4"] += 1
            elif ether_type == 0x86DD:
                ip_versions["IPv6"] += 1
                continue
            else:
                ip_versions["Other"] += 1
                continue
            if len(packet) < 34:
                continue

            ip_offset = 14
            version_ihl = packet[ip_offset]
            ihl = (version_ihl & 0x0F) * 4
            if version_ihl >> 4 != 4 or ihl < 20 or len(packet) < ip_offset + ihl:
                continue

            total_length = struct.unpack("!H", packet[ip_offset + 2:ip_offset + 4])[0]
            if total_length < ihl:
                continue

            src = socket.inet_ntoa(packet[ip_offset + 12:ip_offset + 16])
            dst = socket.inet_ntoa(packet[ip_offset + 16:ip_offset + 20])
            src_label, dst_label = label(src), label(dst)
            endpoint_packets[src_label] += 1
            endpoint_pairs[f"{src_label} -> {dst_label}"] += 1

            protocol = packet[ip_offset + 9]
            fragment_field = struct.unpack("!H", packet[ip_offset + 6:ip_offset + 8])[0]
            fragment_offset = fragment_field & 0x1FFF
            transport_offset = ip_offset + ihl
            available_ip_bytes = min(total_length, len(packet) - ip_offset)

            # Only the first IPv4 fragment contains the start of the transport header.
            if protocol == 6 and fragment_offset == 0:
                if available_ip_bytes >= ihl + 14 and len(packet) >= transport_offset + 14:
                    flags = packet[transport_offset + 13]
                    for bit, name in ((0x01, "FIN"), (0x02, "SYN"), (0x04, "RST")):
                        if flags & bit:
                            tcp_flags[name] += 1

    return {
        "summary_version": 1,
        "frame_count": frame_count,
        "protocol_counts": dict(sorted(protocol_counts.items())),
        "ip_version_counts": {
            name: ip_versions.get(name, 0) for name in ("IPv4", "IPv6", "Other")
        },
        "endpoint_packet_counts": dict(sorted(endpoint_packets.items())),
        "endpoint_pair_counts": dict(sorted(endpoint_pairs.items())),
        "tcp_flags": {
            name: tcp_flags.get(name, 0) for name in ("SYN", "FIN", "RST")
        },
        "redaction_notes": (
            "IPv4 addresses replaced with first-seen endpoint labels; "
            "packet payloads and ports omitted."
        ),
        "limitations": [
            "Classic PCAP with Ethernet link type only.",
            "IPv4 endpoint analysis only; IPv6 is counted as non-IPv4 by the base parser.",
            "VLAN tags, PCAPNG, IP reassembly, TCP retransmission detection, and transport ports are not analysed.",
            "TCP flags are counted only when the first IPv4 fragment contains enough TCP header bytes.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Produce a redacted detail summary from classic Ethernet PCAP."
    )
    parser.add_argument("capture", type=Path, help="Path to a classic .pcap file")
    parser.add_argument("--json", action="store_true", help="Emit JSON summary")
    args = parser.parse_args()

    try:
        summary = parse_details(args.capture)
    except (OSError, PcapError) as error:
        parser.error(str(error))

    if args.json:
        print(json.dumps(summary, indent=2, sort_keys=True))
    else:
        print(f"Frames: {summary['frame_count']}")
        print("Protocol counts:")
        for name, count in summary["protocol_counts"].items():
            print(f"  {name}: {count}")
        print("IP version counts:")
        for name, count in summary["ip_version_counts"].items():
            print(f"  {name}: {count}")
        print("Endpoint packet counts (pseudonymized):")
        for name, count in summary["endpoint_packet_counts"].items():
            print(f"  {name}: {count}")
        print("Endpoint pair counts (pseudonymized):")
        for name, count in summary["endpoint_pair_counts"].items():
            print(f"  {name}: {count}")
        print("TCP flags:")
        for name, count in summary["tcp_flags"].items():
            print(f"  {name}: {count}")
        print(summary["redaction_notes"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
