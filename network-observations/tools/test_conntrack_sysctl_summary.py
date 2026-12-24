"""Synthetic filesystem tests for the read-only conntrack sysctl summariser."""
import tempfile
import unittest
from pathlib import Path
from conntrack_sysctl_summary import read_snapshot


class ConntrackSysctlSummaryTests(unittest.TestCase):
    def fixture(self, directory, values):
        for name, value in values.items():
            (Path(directory) / name).write_text(str(value) + "\n", encoding="ascii")

    def test_calculates_capacity_ratio(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.fixture(tmp, {"nf_conntrack_count": 25, "nf_conntrack_max": 100,
                               "nf_conntrack_acct": 1})
            result = read_snapshot(Path(tmp))
        self.assertEqual(result["capacity_utilisation_percent"], 25.0)
        self.assertEqual(result["values"]["nf_conntrack_acct"], 1)
        self.assertIsNone(result["values"]["nf_conntrack_events"])

    def test_missing_values_are_unavailable_not_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = read_snapshot(Path(tmp))
        self.assertIsNone(result["values"]["nf_conntrack_count"])
        self.assertIsNone(result["capacity_utilisation_percent"])

    def test_zero_maximum_has_no_division(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.fixture(tmp, {"nf_conntrack_count": 0, "nf_conntrack_max": 0})
            result = read_snapshot(Path(tmp))
        self.assertIsNone(result["capacity_utilisation_percent"])
        self.assertIn("capacity", result["read_errors"])

    def test_malformed_value_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.fixture(tmp, {"nf_conntrack_count": "not-an-integer",
                               "nf_conntrack_max": 100})
            result = read_snapshot(Path(tmp))
        self.assertIsNone(result["values"]["nf_conntrack_count"])
        self.assertEqual(result["read_errors"]["nf_conntrack_count"], "ValueError")
        self.assertIsNone(result["capacity_utilisation_percent"])

    def test_negative_count_has_no_capacity_ratio(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.fixture(tmp, {"nf_conntrack_count": -1, "nf_conntrack_max": 10})
            result = read_snapshot(Path(tmp))
        self.assertIsNone(result["capacity_utilisation_percent"])
        self.assertIn("capacity", result["read_errors"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
