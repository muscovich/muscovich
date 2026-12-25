#!/usr/bin/env python3
"""Aggregate `ip -j neigh` JSON without exposing addresses or link-layer IDs."""
from __future__ import annotations
import argparse
import ipaddress
import json
from collections import Counter
from pathlib import Path


def _state(value: object) -> str:
    if isinstance(value, str) and value.strip():
        return value.strip().upper()
    if isinstance(value, list):
        labels = [item.strip().upper() for item in value if isinstance(item, str) and item.strip()]
        if len(labels) == 1:
            return labels[0]
        if len(labels) > 1:
            return "multiple"
    return "unknown"


def summarize(entries: object) -> dict:
    if not isinstance(entries, list):
        raise ValueError("input must be a JSON array, as emitted by `ip -j neigh`")
    states: Counter[str] = Counter()
    families: Counter[str] = Counter()
    router_flags: Counter[str] = Counter()
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise ValueError(f"entry {index}: expected a JSON object")
        states[_state(entry.get("state"))] += 1
        destination = entry.get("dst")
        try:
            address = ipaddress.ip_address(destination)
            families["IPv4" if address.version == 4 else "IPv6"] += 1
        except (ValueError, TypeError):
            families["unknown"] += 1
        router = entry.get("router")
        router_flags["true" if router is True else "false" if router is False else "unknown"] += 1
    return {
        "entries": len(entries),
        "address_families": dict(sorted(families.items())),
        "neighbor_states": dict(sorted(states.items())),
        "router_flag": dict(sorted(router_flags.items())),
        "privacy": "Addresses, link-layer identifiers, interface names, and raw entries are omitted.",
        "interpretation": "A neighbor-cache snapshot is time-dependent and is not a packet history or proof of reachability.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("json_file", type=Path, help="file containing `ip -j neigh` JSON output")
    args = parser.parse_args()
    try:
        data = json.loads(args.json_file.read_text(encoding="utf-8"))
        result = summarize(data)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
