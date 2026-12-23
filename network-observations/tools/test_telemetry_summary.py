"""Synthetic JSONL regression tests for Zeek and Suricata telemetry summaries."""
import json
import tempfile
import unittest
from pathlib import Path
from telemetry_summary import summarise_zeek, summarise_suricata, read_jsonl


class TelemetrySummaryTests(unittest.TestCase):
    def write(self, directory, name, rows):
        path = Path(directory) / name
        path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        return path

    def test_zeek_counts_protocol_state_and_missing_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.write(tmp, "conn.json", [
                {"proto": "tcp", "conn_state": "SF", "service": "http", "id.orig_h": "192.0.2.1"},
                {"proto": "udp", "conn_state": "S0"},
            ])
            result = summarise_zeek(path)
        self.assertEqual(result["records"], 2)
        self.assertEqual(result["protocols"], {"tcp": 1, "udp": 1})
        self.assertEqual(result["connection_states"], {"S0": 1, "SF": 1})
        self.assertEqual(result["services"], {"http": 1, "unknown": 1})
        self.assertNotIn("192.0.2.1", str(result))

    def test_suricata_counts_event_types_and_alert_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.write(tmp, "eve.json", [
                {"event_type": "flow", "src_ip": "192.0.2.2"},
                {"event_type": "alert", "src_ip": "192.0.2.3",
                 "alert": {"severity": 2, "category": "policy", "signature": "synthetic fixture"}},
                {"event_type": "alert", "alert": {}},
            ])
            result = summarise_suricata(path)
        self.assertEqual(result["event_types"], {"alert": 2, "flow": 1})
        self.assertEqual(result["alerts"], 2)
        self.assertEqual(result["alert_severities"], {"2": 1, "unknown": 1})
        self.assertEqual(result["alert_categories"], {"policy": 1, "unknown": 1})
        self.assertNotIn("192.0.2.", str(result))
        self.assertNotIn("synthetic fixture", str(result))

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "empty.json"
            path.write_text("", encoding="utf-8")
            self.assertEqual(summarise_suricata(path)["records"], 0)

    def test_malformed_json_reports_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text('{"ok": true}\nnot-json\n', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, r":2: invalid JSON"):
                list(read_jsonl(path))

    def test_non_object_record_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text('[1, 2]\n', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "must be an object"):
                list(read_jsonl(path))


if __name__ == "__main__":
    unittest.main(verbosity=2)
