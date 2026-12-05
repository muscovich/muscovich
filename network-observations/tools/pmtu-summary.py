#!/usr/bin/env python3
"""Summarise IPv4 ICMP and fragmentation fields from a PCAP using TShark."""

import argparse
import csv
import io
import shutil
import subprocess
import sys
from pathlib import Path

DISPLAY_FILTER = "icmp || (ip.flags.mf == 1) || (ip.frag_offset > 0)"
FIELDS = (
    "frame.number",
    "frame.time_relative",
    "ip.src",
    "ip.dst",
    "ip.len",
    "ip.flags.df",
    "ip.flags.mf",
    "ip.frag_offset",
    "icmp.type",
    "icmp.code",
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Summarise ICMP and IPv4 fragment fields in a capture."
    )
    parser.add_argument("capture", type=Path, help="PCAP or PCAPNG file")
    args = parser.parse_args()

    if not args.capture.is_file():
        parser.error(f"capture file does not exist: {args.capture}")

    tshark = shutil.which("tshark")
    if tshark is None:
        parser.error("tshark was not found in PATH")

    command = [
        tshark,
        "-r",
        str(args.capture),
        "-Y",
        DISPLAY_FILTER,
        "-T",
        "fields",
        "-E",
        "header=y",
        "-E",
        "separator=\\t",
        "-E",
        "quote=d",
    ]
    for field in FIELDS:
        command.extend(["-e", field])

    try:
        result = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError as error:
        print(f"could not execute tshark: {error}", file=sys.stderr)
        return 2

    if result.returncode != 0:
        print(result.stderr.strip(), file=sys.stderr)
        return result.returncode

    reader = csv.DictReader(io.StringIO(result.stdout), delimiter="\\t")
    count = 0

    for row in reader:
        count += 1
        values = [row.get(field, "") or "-" for field in FIELDS]
        print(
            "frame={0} time={1} src={2} dst={3} ip_len={4} "
            "DF={5} MF={6} frag_offset={7} ICMP={8}/{9}".format(*values)
        )

    if count == 0:
        print("No matching ICMP or fragmented IPv4 packets found.")

    print(f"matching_packets={count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
