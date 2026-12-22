# Zeek and Suricata JSONL Summary Helper

This standard-library helper creates privacy-conscious aggregate summaries from Zeek JSON connection logs and Suricata EVE JSON.

## Usage

Run from this directory:

```bash
python telemetry_summary.py --zeek-json conn.log --eve-json eve.json
```

Either input is optional, but at least one must be supplied. Inputs must be newline-delimited JSON objects (one object per line). Zeek's TSV default is not accepted; configure JSON output as documented by your installed Zeek version before using `--zeek-json`.

## Output

- Zeek: record count, protocol counts, connection-state counts, and service counts.
- Suricata: record count, event-type counts, alert count, and alert severity/category counts.

The helper intentionally does not output timestamps, addresses, ports, UIDs, hostnames, signatures, or payloads. Missing fields are grouped as `unknown`; this means unavailable metadata, not zero activity. The helper does not correlate individual Zeek and Suricata records and does not establish that an alert is a true positive.

## Validation

Run:

```bash
python -m unittest -v
```

The tests use synthetic JSONL objects and temporary files. They are not output from a sensor or a real capture. See `telemetry-summary-validation.md` for the exact environment and test boundary.

## Safety and limitations

Use only logs from systems you own or are explicitly authorised to monitor. Review source logs before processing and do not publish raw telemetry. Aggregates can still reveal operational patterns. The helper assumes JSONL, reads local files only, and does not start sensors, inspect packet payloads, or transmit data.

## References

- Zeek conn.log: https://docs.zeek.org/en/current/logs/conn.html
- Zeek JSON logging: https://docs.zeek.org/en/current/scripts/base/frameworks/logging/writers/json.zeek.html
- Suricata EVE JSON: https://docs.suricata.io/en/latest/output/eve/eve-json-output.html
- Python json: https://docs.python.org/3/library/json.html
