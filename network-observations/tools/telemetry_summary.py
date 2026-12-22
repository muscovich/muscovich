#!/usr/bin/env python3
"""Summarise Zeek JSON conn.log and Suricata EVE JSON without emitting identifiers."""
from __future__ import annotations
import argparse
import json
from collections import Counter
from pathlib import Path


def read_jsonl(path: Path):
    with path.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_number}: invalid JSON: {exc.msg}") from exc
            if not isinstance(value, dict):
                raise ValueError(f"{path}:{line_number}: each JSON line must be an object")
            yield value


def summarise_zeek(path: Path) -> dict:
    protocols, states, services = Counter(), Counter(), Counter()
    records = 0
    for item in read_jsonl(path):
        records += 1
        protocols[str(item.get("proto") or "unknown").lower()] += 1
        states[str(item.get("conn_state") or "unknown")] += 1
        services[str(item.get("service") or "unknown")] += 1
    return {"records": records, "protocols": dict(sorted(protocols.items())),
            "connection_states": dict(sorted(states.items())),
            "services": dict(sorted(services.items()))}


def summarise_suricata(path: Path) -> dict:
    event_types, alert_severities, alert_categories = Counter(), Counter(), Counter()
    records = alerts = 0
    for item in read_jsonl(path):
        records += 1
        event_type = str(item.get("event_type") or "unknown")
        event_types[event_type] += 1
        if event_type == "alert":
            alerts += 1
            alert = item.get("alert")
            if not isinstance(alert, dict):
                alert = {}
            alert_severities[str(alert.get("severity") or "unknown")] += 1
            alert_categories[str(alert.get("category") or "unknown")] += 1
    return {"records": records, "event_types": dict(sorted(event_types.items())),
            "alerts": alerts, "alert_severities": dict(sorted(alert_severities.items())),
            "alert_categories": dict(sorted(alert_categories.items()))}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zeek-json", type=Path, help="Zeek JSON conn.log")
    parser.add_argument("--eve-json", type=Path, help="Suricata EVE JSON file")
    args = parser.parse_args()
    if not args.zeek_json and not args.eve_json:
        parser.error("provide --zeek-json and/or --eve-json")
    result = {}
    try:
        if args.zeek_json:
            result["zeek"] = summarise_zeek(args.zeek_json)
        if args.eve_json:
            result["suricata"] = summarise_suricata(args.eve_json)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
