"""Regression tests for the educational classic-PCAP summary parser.

All fixtures are synthetic byte sequences. No network capture is performed.
Run from this directory with: python -m unittest -v
"""
import struct
import tempfile
import unittest
from pathlib import Path

from pcap_summary import PcapError, parse_capture


def ethernet_ipv4(protocol=6, ihl_words=5, payload=b""):
    ip_header = bytearray(ihl_words * 4)
    ip_header[0] = (4 << 4) | ihl_words
    ip_header[9] = protocol
    return b"\x00" * 12 + struct.pack("!H", 0x0800) + bytes(ip_header) + payload


def pcap_bytes(packets, endian="<", magic=b"\xd4\xc3\xb2\xa1",
               linktype=1, snaplen=65535):
    header = magic + struct.pack(
        endian + "HHIIII", 2, 4, 0, 0, snaplen, linktype
    )
    records = b""
    for packet in packets:
        records += struct.pack(
            endian + "IIII", 1, 0, len(packet), len(packet)
        ) + packet
    return header + records


class PcapSummaryTests(unittest.TestCase):
    def parse_bytes(self, data):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.pcap"
            path.write_bytes(data)
            return parse_capture(path)

    def test_protocol_classification(self):
        packets = [
            ethernet_ipv4(6),
            ethernet_ipv4(17),
            ethernet_ipv4(1),
            b"\x00" * 12 + struct.pack("!H", 0x86DD) + b"\x00" * 40,
        ]
        total, counts = self.parse_bytes(pcap_bytes(packets))
        self.assertEqual(total, 4)
        self.assertEqual(
            counts,
            {"TCP": 1, "UDP": 1, "ICMP": 1, "NON_IPV4_ETHERNET": 1},
        )

    def test_big_endian_capture(self):
        data = pcap_bytes(
            [ethernet_ipv4(6)], ">", b"\xa1\xb2\xc3\xd4"
        )
        total, counts = self.parse_bytes(data)
        self.assertEqual((total, counts["TCP"]), (1, 1))

    def test_nanosecond_magic(self):
        data = pcap_bytes(
            [ethernet_ipv4(17)], "<", b"\x4d\x3c\xb2\xa1"
        )
        total, counts = self.parse_bytes(data)
        self.assertEqual((total, counts["UDP"]), (1, 1))

    def test_ipv4_options_are_skipped_correctly(self):
        data = pcap_bytes([
            ethernet_ipv4(6, ihl_words=6, payload=b"\x00" * 4)
        ])
        total, counts = self.parse_bytes(data)
        self.assertEqual((total, counts["TCP"]), (1, 1))

    def test_truncated_ethernet_is_counted(self):
        total, counts = self.parse_bytes(pcap_bytes([b"\x00" * 8]))
        self.assertEqual((total, counts["TRUNCATED_ETHERNET"]), (1, 1))

    def test_unsupported_linktype_is_rejected(self):
        with self.assertRaisesRegex(PcapError, "Unsupported link type"):
            self.parse_bytes(pcap_bytes([], linktype=101))

    def test_truncated_record_data_is_rejected(self):
        data = pcap_bytes([ethernet_ipv4()])
        with self.assertRaisesRegex(PcapError, "Truncated packet data"):
            self.parse_bytes(data[:-3])

    def test_invalid_magic_is_rejected(self):
        data = b"not-a-pcap".ljust(24, b"\x00")
        with self.assertRaisesRegex(PcapError, "Unknown PCAP magic"):
            self.parse_bytes(data)


if __name__ == "__main__":
    unittest.main(verbosity=2)
