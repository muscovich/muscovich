#!/usr/bin/env python3
"""Read-only, privacy-conscious summary of local listening sockets.

Requires Linux iproute2 with JSON output support (ss -j) and Python 3.
The script does not open network connections, change firewall state, or scan
ports. Raw addresses and process identifiers are hidden unless explicitly
requested on the command line.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import Counter
from typing import Any


def run_ss(arguments: list[str]) -> list[dict[str, Any]]:
    command = ["ss", "-j", *arguments]
    result = subprocess.run(command, capture_output=True, text=True, check=False)

    if result.returncode != 0:
        message = result.stderr.strip() or f"ss exited with status {result.returncode}"
        raise RuntimeError(message)

    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"ss returned invalid JSON: {exc}") from exc

    if not isinstance(payload, list):
        raise RuntimeError("unexpected ss JSON shape: expected a list")

    return [item for item in payload if isinstance(item, dict)]


def local_endpoint(item: dict[str, Any]) -> tuple[str, str]:
    """Support the local object used by current ss JSON output."""
    local = item.get("local")
    if not isinstance(local, dict):
        local = item.get("src")
    if not isinstance(local, dict):
        return "", ""

    address = str(local.get("address", ""))
    port = str(local.get("port", ""))
    return address, port


def classify(address: str) -> str:
    if address in {"127.0.0.1", "::1"}:
        return "loopback"
    if address in {"0.0.0.0", "::", "*"}:
        return "wildcard"
    if not address:
        return "unknown"
    return "specific-address"


def process_names(item: dict[str, Any]) -> list[str]:
    entries = item.get("process", [])
    if not isinstance(entries, list):
        return []

    names = {
        str(entry.get("name", "unknown"))
        for entry in entries
        if isinstance(entry, dict)
    }
    return sorted(names)


def inspect(protocol: str, args: argparse.Namespace) -> list[dict[str, Any]]:
    # TCP and UDP are queried separately so protocol labels do not depend on
    # optional fields in the ss JSON schema.
    flags = ["-l", "-n", "-t"] if protocol == "tcp" else ["-l", "-n", "-u"]
    records = run_ss(flags)
    output = []

    for record in records:
        address, port = local_endpoint(record)
        row: dict[str, Any] = {
            "protocol": protocol,
            "binding": classify(address),
            "port": port or "unknown",
        }

        if args.show_addresses:
            row["local_address"] = address or "unknown"

        if args.show_processes:
            row["process_names"] = process_names(record)

        output.append(row)

    return output


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Summarise local listening TCP and bound UDP sockets."
    )
    parser.add_argument(
        "--show-addresses",
        action="store_true",
        help="print local addresses (keep output private or redact before sharing)",
    )
    parser.add_argument(
        "--show-processes",
        action="store_true",
        help="print process names where ss exposes them",
    )
    args = parser.parse_args()

    try:
        rows = inspect("tcp", args) + inspect("udp", args)
    except FileNotFoundError:
        print("error: ss was not found; install/use iproute2 if authorised", file=sys.stderr)
        return 1
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        print("Check ss JSON support and record the iproute2 version.", file=sys.stderr)
        return 1

    counts = Counter((row["protocol"], row["binding"]) for row in rows)

    for row in rows:
        print(json.dumps(row, sort_keys=True))

    summary = {
        "total_records": len(rows),
        "counts": {
            f"{protocol}_{binding}": count
            for (protocol, binding), count in sorted(counts.items())
        },
        "privacy": {
            "addresses_shown": args.show_addresses,
            "process_names_shown": args.show_processes,
        },
    }
    print(json.dumps({"summary": summary}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
