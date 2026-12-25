# Neighbor Cache Summary - Synthetic Validation

**Evidence type:** Assistant-executed tests and CLI run using synthetic JSON fixtures in an isolated Linux container. No host neighbor table, user device, or live network was inspected.

## Environment

- Python 3.13.5
- Linux container
- Python standard library only

## Unit tests

Command:

```bash
python -m unittest -v
```

Observed result:

```text
Ran 7 tests in 0.000s

OK
```

Coverage includes IPv4/IPv6 and state aggregation, missing/invalid fields, multiple state labels, empty input, invalid top-level shape, non-object entries, and privacy checks confirming that addresses, interface names, and link-layer identifiers do not appear in the summary.

## CLI exercise

The CLI was run against a hand-authored synthetic JSON file containing two documentation-range examples: one IPv4 entry and one IPv6 entry. The tool returned two entries, one IPv4 and one IPv6, one REACHABLE and one STALE state, and one true and one false router flag. The input used synthetic interface and link-layer identifiers; the summary did not emit them.

These counts are fixture-derived, not observations from an actual neighbor cache.

## Additional checks

`python -m py_compile neigh_summary.py test_neigh_summary.py` completed successfully.

## Limitations

- No real `ip -j neigh` output was processed.
- No route lookup, ARP/NDP packet capture, or gateway reachability test was performed.
- Output is aggregate only; it cannot correlate a neighbor entry to a route or packet.
- Kernel/iproute2 JSON representations may vary; unsupported or malformed entries are rejected or counted as unknown rather than inferred.
