"""Synthetic regression tests for DHCPv4 DORA sequence aggregation."""
import unittest
from dhcp_dora_summary import summarize


class DORASummaryTests(unittest.TestCase):
    def event(self, frame, kind, xid="0x1234", client="02:00:00:00:00:01"):
        return {"frame_number": frame, "message_type": kind, "xid": xid, "client_hw_addr": client}

    def test_complete_dora(self):
        result = summarize([self.event(1, 1), self.event(2, 2), self.event(3, 3), self.event(4, 5)])
        self.assertEqual(result["outcomes"], {"complete_dora": 1})

    def test_order_matters(self):
        result = summarize([self.event(1, 1), self.event(3, 2), self.event(2, 3), self.event(4, 5)])
        self.assertEqual(result["outcomes"], {"incomplete_discovery": 1})

    def test_nak_is_not_ack(self):
        result = summarize([self.event(1, 1), self.event(2, 2), self.event(3, 3), self.event(4, 6)])
        self.assertEqual(result["outcomes"], {"request_nak": 1})

    def test_transactions_grouped_by_xid_and_client(self):
        rows = [self.event(1, 1), self.event(2, 2), self.event(3, 3), self.event(4, 5),
                self.event(5, 1, xid="0x5678")]
        self.assertEqual(summarize(rows)["transactions"], 2)

    def test_sensitive_identifiers_not_emitted(self):
        result = summarize([self.event(1, 1), self.event(2, 2), self.event(3, 3), self.event(4, 5)])
        self.assertNotIn("0x1234", str(result))
        self.assertNotIn("02:00:00:00:00:01", str(result))

    def test_invalid_record_rejected(self):
        with self.assertRaisesRegex(ValueError, "record 0"):
            summarize([{"frame_number": 1}])

    def test_non_array_rejected(self):
        with self.assertRaisesRegex(ValueError, "JSON array"):
            summarize({"xid": "x"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
