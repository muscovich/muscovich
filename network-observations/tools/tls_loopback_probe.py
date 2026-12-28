#!/usr/bin/env python3
"""Perform a verified TLS handshake and tiny exchange on IPv4 loopback only."""
from __future__ import annotations
import argparse
import json
import socket
import ssl
import threading
from pathlib import Path

HOST = "127.0.0.1"
SERVER_NAME = "localhost"
REQUEST = b"network-observations-loopback-probe"
RESPONSE = b"loopback-tls-ok"


def run_probe(cert: Path, key: Path, ca: Path) -> dict:
    for label, path in (("certificate", cert), ("private key", key), ("CA certificate", ca)):
        if not path.is_file():
            raise FileNotFoundError(f"{label} file not found: {path}")

    server_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    server_context.load_cert_chain(certfile=str(cert), keyfile=str(key))
    client_context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH, cafile=str(ca))
    client_context.check_hostname = True
    client_context.verify_mode = ssl.CERT_REQUIRED

    ready = threading.Event()
    server_result: dict = {}
    server_error: list[BaseException] = []

    def serve(listener: socket.socket) -> None:
        try:
            ready.set()
            raw, _ = listener.accept()
            raw.settimeout(5)
            with raw, server_context.wrap_socket(raw, server_side=True) as tls:
                received = tls.recv(len(REQUEST))
                if received != REQUEST:
                    raise RuntimeError("unexpected loopback application marker")
                tls.sendall(RESPONSE)
                server_result["version"] = tls.version()
                cipher = tls.cipher()
                server_result["cipher"] = cipher[0] if cipher else None
        except BaseException as exc:
            server_error.append(exc)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind((HOST, 0))
        listener.listen(1)
        listener.settimeout(5)
        port = listener.getsockname()[1]
        thread = threading.Thread(target=serve, args=(listener,), daemon=True)
        thread.start()
        if not ready.wait(5):
            raise TimeoutError("loopback server did not become ready")
        with socket.create_connection((HOST, port), timeout=5) as raw:
            with client_context.wrap_socket(raw, server_hostname=SERVER_NAME) as tls:
                tls.sendall(REQUEST)
                reply = tls.recv(len(RESPONSE))
                if reply != RESPONSE:
                    raise RuntimeError("unexpected loopback TLS response")
                peer = tls.getpeercert()
                result = {
                    "scope": "IPv4 loopback only (127.0.0.1)",
                    "hostname_verified": True,
                    "certificate_verification": "CERT_REQUIRED; trusted CA supplied",
                    "tls_version": tls.version(),
                    "cipher": tls.cipher()[0] if tls.cipher() else None,
                    "peer_subject_alt_names": [value for kind, value in peer.get("subjectAltName", ()) if kind == "DNS"],
                    "application_exchange": "expected marker and acknowledgement received",
                }
        thread.join(timeout=5)
        if thread.is_alive():
            raise TimeoutError("loopback server thread did not finish")
        if server_error:
            raise RuntimeError(f"loopback server failed: {server_error[0]}") from server_error[0]
        result["server_tls_version"] = server_result.get("version")
        result["server_cipher"] = server_result.get("cipher")
        return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cert", required=True, type=Path, help="local server certificate PEM")
    parser.add_argument("--key", required=True, type=Path, help="matching private key PEM")
    parser.add_argument("--ca", required=True, type=Path, help="CA certificate PEM trusted by the client")
    args = parser.parse_args()
    try:
        print(json.dumps(run_probe(args.cert, args.key, args.ca), indent=2, sort_keys=True))
    except (OSError, ssl.SSLError, RuntimeError, TimeoutError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
