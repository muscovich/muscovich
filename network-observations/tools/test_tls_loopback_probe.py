"""Unit tests for safe TLS loopback probe input validation and scope constants."""
import tempfile
import unittest
from pathlib import Path
from tls_loopback_probe import HOST, SERVER_NAME, REQUEST, RESPONSE, run_probe


class TLSLoopbackProbeTests(unittest.TestCase):
    def test_scope_is_loopback_and_markers_are_distinct(self):
        self.assertEqual(HOST, "127.0.0.1")
        self.assertEqual(SERVER_NAME, "localhost")
        self.assertNotEqual(REQUEST, RESPONSE)

    def test_missing_certificate_fails_before_network_activity(self):
        with tempfile.TemporaryDirectory() as directory:
            missing = Path(directory) / "missing.pem"
            with self.assertRaisesRegex(FileNotFoundError, "certificate file not found"):
                run_probe(missing, missing, missing)

    def test_missing_private_key_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            cert = Path(directory) / "cert.pem"
            ca = Path(directory) / "ca.pem"
            cert.write_text("fixture", encoding="utf-8")
            ca.write_text("fixture", encoding="utf-8")
            with self.assertRaisesRegex(FileNotFoundError, "private key file not found"):
                run_probe(cert, Path(directory) / "key.pem", ca)


if __name__ == "__main__":
    unittest.main(verbosity=2)
