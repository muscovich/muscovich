#!/usr/bin/env python3
"""Summarise DHCPv4 DORA exchanges from JSON event records."""
from __future__ import annotations
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

NAMES = {1: "DISCOVER", 2: "OFFER", 3: "REQUEST", 5: "ACK", 6: "NAK"}
ORDER = ("DISCOVER", "OFFER", "REQUEST", "ACK")


def summarize(records: object) -> dict:
    if not isinstance(records, list):
        raise ValueError("input must be a JSON array of DHCP event objects")
    groups = defaultdict(list)
    counts = Counter()
    for index, row in enumerate(records):
        if not isinstance(row, dict):
            raise ValueError(f"record {index}: expected an object")
        try:
            xid = str(row["xid"]).strip().lower()
            client = str(row["client_hw_addr"]).strip().lower()
            frame = int(row["frame_number"])
            message_type = int(row["message_type"])
        except (KeyError, TypeError, ValueError):
            raise ValueError(f"record {index}: xid, client_hw_addr, frame_number and numeric message_type are required")
        if not xid or not client or frame < 0 or message_type not in NAMES:
            raise ValueError(f"record {index}: invalid transaction key, frame number, or unsupported message type")
        name = NAMES[message_type]
        counts[name] += 1
        # Identifiers are only in-memory grouping keys and never appear in output.
        groups[(xid, client)].append((frame, name))

    outcomes = Counter()
    for events in groups.values():
        names = [name for _, name in sorted(events)]
        position = -1
        complete = True
        for stage in ORDER:
            try:
                position = names.index(stage, position + 1)
            except ValueError:
                complete = False
                break
        if complete:
            outcomes["complete_dora"] += 1
        elif "NAK" in names and "REQUEST" in names:
            outcomes["request_nak"] += 1
        elif "DISCOVER" in names:
            outcomes["incomplete_discovery"] += 1
        else:
            outcomes["other_or_renewal"] += 1

    return {
        "transactions": len(groups),
        "outcomes": dict(sorted(outcomes.items())),
        "message_counts": dict(sorted(counts.items())),
        "privacy": "Transaction IDs and client hardware addresses are used only for grouping and are not emitted.",
        "interpretation": "Aggregate sequence classification only; not proof of lease success or server health.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("json_file", type=Path, help="JSON array of normalised DHCP event objects")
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
