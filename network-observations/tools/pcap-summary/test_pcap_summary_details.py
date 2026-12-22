"""Synthetic regression tests for redacted PCAP detail summaries."""
import struct
import tempfile
import unittest
from pathlib import Path

from pcap_summary_details import parse_details


def ipv4_frame(src=b"\xc0\x00\x02\x0a", dst=b"\xc0\x00\x02\x14", proto=6, transport=b"\x00" * 20):
    ip = bytearray(20)
    ip[0] = 0x45
    ip[2:4] = struct.pack("!H", 20 + len(transport))
    ip[8] = 64
    ip[9] = proto
    ip[12:16] = src
    ip[16:20] = dst
    return b"\x00" * 12 + struct.pack("!H", 0x0800) + bytes(ip) + transport


def make_pcap(frames):
    header = b"\xd4\xc3\xb2\xa1" + struct.pack("<HHIIII", 2, 4, 0, 0, 65535, 1)
    records = b"".join(
        struct.pack("<IIII", 1, 0, len(frame), len(frame)) + frame
        for frame in frames
    )
    return header + records


def ipv6_frame():
    header = bytearray(40)
    header[0] = 0x60
    header[4:6] = struct.pack("!H", 0)
    header[6] = 59
    return b"\x00" * 12 + struct.pack("!H", 0x86DD) + bytes(header)


class DetailSummaryTests(unittest.TestCase):
    def run_fixture(self, frames):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.pcap"
            path.write_bytes(make_pcap(frames))
            return parse_details(path)

    def test_redacts_addresses_and_counts_directional_pair(self):
        result = self.run_fixture([ipv4_frame()])
        self.assertEqual(result["frame_count"], 1)
        self.assertEqual(result["endpoint_packet_counts"], {"endpoint-01": 1})
        self.assertEqual(
            result["endpoint_pair_counts"],
            {"endpoint-01 -> endpoint-02": 1},
        )
        self.assertNotIn("192.0.2.10", str(result))
        self.assertNotIn("192.0.2.20", str(result))

    def test_counts_syn_fin_rst_flags(self):
        syn = b"\x00" * 13 + b"\x02" + b"\x00" * 6
        fin = b"\x00" * 13 + b"\x01" + b"\x00" * 6
        rst = b"\x00" * 13 + b"\x04" + b"\x00" * 6
        result = self.run_fixture([
            ipv4_frame(transport=syn),
            ipv4_frame(transport=fin),
            ipv4_frame(transport=rst),
        ])
        self.assertEqual(
            result["tcp_flags"], {"SYN": 1, "FIN": 1, "RST": 1}
        )

    def test_udp_does_not_increment_tcp_flags(self):
        result = self.run_fixture([
            ipv4_frame(proto=17, transport=b"\x00" * 8)
        ])
        self.assertEqual(
            result["tcp_flags"], {"SYN": 0, "FIN": 0, "RST": 0}
        )

    def test_ip_version_counts_include_ipv6(self):
        result = self.run_fixture([ipv4_frame(), ipv6_frame()])
        self.assertEqual(
            result["ip_version_counts"],
            {"IPv4": 1, "IPv6": 1, "Other": 0},
        )

    def test_empty_capture(self):
        result = self.run_fixture([])
        self.assertEqual(result["frame_count"], 0)
        self.assertEqual(result["endpoint_pair_counts"], {})


if __name__ == "__main__":
    unittest.main(verbosity=2)
