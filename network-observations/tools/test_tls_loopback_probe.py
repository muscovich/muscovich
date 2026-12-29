"""Loopback-only TLS probe tests; certificates are ephemeral test fixtures."""
import shutil
import ssl
import subprocess
import tempfile
import unittest
from pathlib import Path
from tls_loopback_probe import HOST, SERVER_NAME, REQUEST, RESPONSE, run_probe


class TLSLoopbackProbeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if shutil.which("openssl") is None:
            raise unittest.SkipTest("OpenSSL CLI is required for ephemeral certificate fixtures")

    def make_certificate(self, directory: Path, san: str):
        cert = directory / "cert.pem"
        key = directory / "key.pem"
        subprocess.run([
            "openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
            "-keyout", str(key), "-out", str(cert), "-days", "1",
            "-subj", "/CN=loopback-test", "-addext", f"subjectAltName=DNS:{san}",
        ], check=True, capture_output=True, text=True)
        return cert, key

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

    def test_trusted_local_certificate_completes_verified_handshake(self):
        with tempfile.TemporaryDirectory() as directory:
            cert, key = self.make_certificate(Path(directory), "localhost")
            result = run_probe(cert, key, cert)
            self.assertTrue(result["hostname_verified"])
            self.assertEqual(result["peer_subject_alt_names"], ["localhost"])
            self.assertEqual(result["tls_version"], result["server_tls_version"])
            self.assertEqual(result["cipher"], result["server_cipher"])
            self.assertEqual(
                result["application_exchange"],
                "expected marker and acknowledgement received",
            )

    def test_trusted_certificate_with_wrong_hostname_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            cert, key = self.make_certificate(Path(directory), "not-localhost")
            with self.assertRaises(ssl.SSLCertVerificationError):
                run_probe(cert, key, cert)


if __name__ == "__main__":
    unittest.main(verbosity=2)
