"""Synthetic regression tests for DHCPv6 exchange classification."""
import unittest
from dhcpv6_exchange_summary import summarize


class DHCPv6SummaryTests(unittest.TestCase):
    def event(self, frame, kind, key="opaque-client-exchange", rapid=False):
        return {"frame_number": frame, "message_type": kind, "exchange_key": key, "rapid_commit": rapid}

    def test_four_message_exchange(self):
        rows = [self.event(1, 1), self.event(2, 2), self.event(3, 3), self.event(4, 7)]
        self.assertEqual(summarize(rows)["outcomes"], {"four_message_solicit_exchange": 1})

    def test_rapid_commit_exchange(self):
        rows = [self.event(1, 1, rapid=True), self.event(2, 7)]
        self.assertEqual(summarize(rows)["outcomes"], {"rapid_commit_solicit_reply": 1})

    def test_solicit_without_rapid_commit_is_not_fast_path(self):
        rows = [self.event(1, 1), self.event(2, 7)]
        self.assertEqual(summarize(rows)["outcomes"], {"incomplete_or_unmatched_solicit": 1})

    def test_renew_and_rebind_are_distinct(self):
        rows = [self.event(1, 5, "renew"), self.event(2, 7, "renew"),
                self.event(3, 6, "rebind"), self.event(4, 7, "rebind")]
        self.assertEqual(summarize(rows)["outcomes"], {"rebind_reply": 1, "renew_reply": 1})

    def test_out_of_order_exchange_not_complete(self):
        rows = [self.event(1, 1), self.event(2, 3), self.event(3, 2), self.event(4, 7)]
        self.assertEqual(summarize(rows)["outcomes"], {"incomplete_or_unmatched_solicit": 1})

    def test_exchange_key_not_emitted(self):
        result = summarize([self.event(1, 1, "private-key-xyz")])
        self.assertNotIn("private-key-xyz", str(result))

    def test_bad_records_rejected(self):
        with self.assertRaisesRegex(ValueError, "record 0"):
            summarize([{"frame_number": 1}])
        with self.assertRaisesRegex(ValueError, "JSON array"):
            summarize({"message_type": 1})


if __name__ == "__main__":
    unittest.main(verbosity=2)
