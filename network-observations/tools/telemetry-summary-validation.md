# Telemetry JSON Summary - Synthetic Validation

**Evidence type:** Assistant-executed unit tests and synthetic JSONL fixtures in an isolated container. No sensor output, user-device activity, or live network capture is claimed.

## Scope

The helper at `telemetry_summary.py` reads newline-delimited JSON objects from Zeek JSON connection logs and Suricata EVE JSON. It emits aggregate counts without printing source addresses, ports, timestamps, UIDs, hostnames, alert signatures, or packet payloads.

## Environment

- Python: 3.13 (container runtime)
- Platform: Linux container
- Dependencies: Python standard library only

## Tests

Command:

```bash
python -m unittest -v
```

Observed result:

```text
Ran 5 tests in 0.004s

OK
```

The five synthetic tests cover Zeek protocol/state/service counts, Suricata event and alert metadata counts, empty files, malformed JSON with line reporting, and rejection of non-object JSON records.

## CLI exercise

The CLI was run against two hand-authored synthetic JSONL files. The Zeek fixture contained two records (one TCP and one UDP); the EVE fixture contained one flow event and one alert event. Documentation-only IPv4 addresses were included in fixture input to check that the summary did not echo them.

Observed aggregate values:
- Zeek: 2 records; TCP 1, UDP 1; states SF 1 and S0 1; service http 1 and unknown 1.
- Suricata: 2 records; one flow and one alert; severity 2 count 1; category "Potentially Bad Traffic" count 1.

These are fixture-derived outputs, not observed network behaviour or findings about a real system.

## Limitations

- Only JSONL objects are supported; Zeek TSV logs need a separate parser or JSON writer configuration.
- No per-connection correlation between Zeek and Suricata records is performed.
- Missing fields are counted as unknown; they are not evidence that an event did not occur.
- Aggregate service, state, category, and severity counts may still expose operational patterns.
- No live Zeek/Suricata sensor run or TShark comparison was performed.

## Reproduction

From this directory, run the unit-test command above. To exercise the CLI, prepare local synthetic JSONL files and pass them with `--zeek-json` and/or `--eve-json`.
