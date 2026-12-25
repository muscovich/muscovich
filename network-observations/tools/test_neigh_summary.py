"""Synthetic regression tests for privacy-conscious `ip -j neigh` summaries."""
import unittest
from neigh_summary import summarize


class NeighborSummaryTests(unittest.TestCase):
    def test_counts_address_families_and_states(self):
        rows = [
            {"dst": "192.0.2.1", "dev": "eth0", "lladdr": "02:00:00:00:00:01", "state": ["REACHABLE"], "router": True},
            {"dst": "2001:db8::1", "dev": "eth0", "lladdr": "02:00:00:00:00:02", "state": ["STALE"], "router": False},
        ]
        result = summarize(rows)
        self.assertEqual(result["entries"], 2)
        self.assertEqual(result["address_families"], {"IPv4": 1, "IPv6": 1})
        self.assertEqual(result["neighbor_states"], {"REACHABLE": 1, "STALE": 1})
        self.assertEqual(result["router_flag"], {"false": 1, "true": 1})

    def test_missing_and_unrecognised_fields_are_unknown(self):
        result = summarize([{"dst": "not-an-ip", "state": None}])
        self.assertEqual(result["address_families"], {"unknown": 1})
        self.assertEqual(result["neighbor_states"], {"unknown": 1})
        self.assertEqual(result["router_flag"], {"unknown": 1})

    def test_multiple_state_labels_are_not_double_counted(self):
        result = summarize([{"dst": "192.0.2.8", "state": ["STALE", "NOARP"]}])
        self.assertEqual(result["neighbor_states"], {"multiple": 1})

    def test_empty_array(self):
        result = summarize([])
        self.assertEqual(result["entries"], 0)
        self.assertEqual(result["neighbor_states"], {})

    def test_top_level_object_rejected(self):
        with self.assertRaisesRegex(ValueError, "JSON array"):
            summarize({"dst": "192.0.2.1"})

    def test_non_object_entry_rejected(self):
        with self.assertRaisesRegex(ValueError, "entry 0"):
            summarize(["192.0.2.1"])

    def test_identifiers_are_not_in_output(self):
        result = summarize([{"dst": "192.0.2.77", "dev": "private-iface", "lladdr": "02:00:00:00:00:77", "state": "DELAY"}])
        rendered = str(result)
        self.assertNotIn("192.0.2.77", rendered)
        self.assertNotIn("private-iface", rendered)
        self.assertNotIn("02:00:00:00:00:77", rendered)


if __name__ == "__main__":
    unittest.main(verbosity=2)
