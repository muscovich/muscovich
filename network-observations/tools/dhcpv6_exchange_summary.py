#!/usr/bin/env python3
"""Summarise normalised DHCPv6 exchanges without emitting exchange identifiers."""
from __future__ import annotations
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

NAMES = {
    1: "SOLICIT", 2: "ADVERTISE", 3: "REQUEST", 4: "CONFIRM",
    5: "RENEW", 6: "REBIND", 7: "REPLY", 8: "RELEASE",
    9: "DECLINE", 10: "RECONFIGURE", 11: "INFORMATION_REQUEST",
}


def _has_order(names: list[str], expected: tuple[str, ...]) -> bool:
    position = -1
    for stage in expected:
        try:
            position = names.index(stage, position + 1)
        except ValueError:
            return False
    return True


def summarize(records: object) -> dict:
    if not isinstance(records, list):
        raise ValueError("input must be a JSON array of DHCPv6 event objects")
    groups: dict[str, list[tuple[int, str, bool]]] = defaultdict(list)
    message_counts: Counter[str] = Counter()
    for index, row in enumerate(records):
        if not isinstance(row, dict):
            raise ValueError(f"record {index}: expected an object")
        try:
            exchange_key = str(row["exchange_key"]).strip()
            frame = int(row["frame_number"])
            message_type = int(row["message_type"])
        except (KeyError, TypeError, ValueError):
            raise ValueError(f"record {index}: exchange_key, frame_number and numeric message_type are required")
        rapid_commit = row.get("rapid_commit", False)
        if not exchange_key or frame < 0 or message_type not in NAMES or not isinstance(rapid_commit, bool):
            raise ValueError(f"record {index}: invalid exchange key, frame number, message type, or rapid_commit flag")
        name = NAMES[message_type]
        message_counts[name] += 1
        groups[exchange_key].append((frame, name, rapid_commit))

    outcomes: Counter[str] = Counter()
    for events in groups.values():
        events.sort(key=lambda item: item[0])
        names = [name for _, name, _ in events]
        rapid_solicit = any(name == "SOLICIT" and rapid for _, name, rapid in events)
        if rapid_solicit and _has_order(names, ("SOLICIT", "REPLY")) and "ADVERTISE" not in names and "REQUEST" not in names:
            outcomes["rapid_commit_solicit_reply"] += 1
        elif _has_order(names, ("SOLICIT", "ADVERTISE", "REQUEST", "REPLY")):
            outcomes["four_message_solicit_exchange"] += 1
        elif _has_order(names, ("RENEW", "REPLY")):
            outcomes["renew_reply"] += 1
        elif _has_order(names, ("REBIND", "REPLY")):
            outcomes["rebind_reply"] += 1
        elif _has_order(names, ("INFORMATION_REQUEST", "REPLY")):
            outcomes["information_request_reply"] += 1
        elif _has_order(names, ("CONFIRM", "REPLY")):
            outcomes["confirm_reply"] += 1
        elif any(name in names for name in ("RELEASE", "DECLINE")) and "REPLY" in names:
            outcomes["release_or_decline_reply"] += 1
        elif "SOLICIT" in names:
            outcomes["incomplete_or_unmatched_solicit"] += 1
        else:
            outcomes["other_or_incomplete_exchange"] += 1

    return {
        "exchanges": len(groups),
        "outcomes": dict(sorted(outcomes.items())),
        "message_counts": dict(sorted(message_counts.items())),
        "privacy": "Opaque exchange keys are used only for grouping and are not emitted.",
        "interpretation": "Sequence heuristic over decoded inner DHCPv6 messages; not proof of address assignment or service health.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("json_file", type=Path, help="JSON array of normalised DHCPv6 event objects")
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
