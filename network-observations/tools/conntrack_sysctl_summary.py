#!/usr/bin/env python3
"""Summarise selected local Netfilter conntrack sysctls (read-only)."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

KEYS = (
    "nf_conntrack_count",
    "nf_conntrack_max",
    "nf_conntrack_acct",
    "nf_conntrack_events",
    "nf_conntrack_checksum",
)


def read_snapshot(directory: Path) -> dict:
    values: dict[str, int | None] = {}
    errors: dict[str, str] = {}
    for key in KEYS:
        path = directory / key
        try:
            raw = path.read_text(encoding="ascii").strip()
            values[key] = int(raw, 10)
        except FileNotFoundError:
            values[key] = None
        except (OSError, UnicodeError, ValueError) as exc:
            values[key] = None
            errors[key] = type(exc).__name__

    current = values["nf_conntrack_count"]
    maximum = values["nf_conntrack_max"]
    if current is None or maximum is None:
        utilisation = None
    elif maximum <= 0 or current < 0:
        utilisation = None
        errors["capacity"] = "negative count or non-positive maximum; ratio undefined"
    else:
        utilisation = round(current / maximum * 100, 2)

    return {
        "source": "local sysctl files",
        "values": values,
        "capacity_utilisation_percent": utilisation,
        "read_errors": errors,
        "interpretation": (
            "Snapshot only: count/max is not a measure of packet loss, firewall policy, "
            "or application health. Values may change immediately after reading."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "directory", nargs="?", type=Path,
        default=Path("/proc/sys/net/netfilter"),
        help="sysctl directory (default: /proc/sys/net/netfilter)",
    )
    args = parser.parse_args()
    print(json.dumps(read_snapshot(args.directory), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
