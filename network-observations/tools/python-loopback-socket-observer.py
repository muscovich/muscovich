#!/usr/bin/env python3
"""Demonstrate a TCP exchange using only the local IPv4 loopback interface.

The program binds to 127.0.0.1 and an ephemeral port. It does not connect to
external hosts, scan ports, or capture unrelated traffic.
"""

from __future__ import annotations

import socket


def main() -> None:
    payload = b"local-loopback-observation"

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind(("127.0.0.1", 0))
        server.listen(1)
        server.settimeout(5)

        host, port = server.getsockname()
        print(f"listener={host}:{port}")

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(5)
            client.connect((host, port))
            client.sendall(payload)

            connection, peer = server.accept()
            with connection:
                connection.settimeout(5)
                received = connection.recv(1024)

        print(f"peer={peer[0]}:{peer[1]}")
        print(f"sent_bytes={len(payload)}")
        print(f"received_bytes={len(received)}")
        print(f"payload_matches={received == payload}")


if __name__ == "__main__":
    main()
