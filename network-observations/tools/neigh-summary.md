# Privacy-conscious Linux Neighbor Cache Summary

This standard-library helper summarizes JSON output from `ip -j neigh` without printing neighbor addresses, link-layer addresses, interface names, or raw entries.

## Usage

On a Linux host you own or are authorised to inspect, save the read-only command output locally:

```bash
ip -j neigh > neighbors.json
python tools/neigh_summary.py neighbors.json
```

The tool does not execute `ip`, access the host neighbor table, or send network traffic. It processes only the JSON file supplied to it.

## Summary fields

- Total number of entries.
- IPv4, IPv6, and unrecognised address-family counts.
- Neighbor state counts, including an `unknown` bucket for missing state.
- Router-flag true/false/unknown counts.

Multiple state labels on a single entry are grouped as `multiple` rather than counted as separate neighbors. Invalid top-level JSON shapes and non-object entries are rejected.

## Interpretation limits

The neighbor table is a time-dependent cache, not a packet history. A REACHABLE entry does not prove end-to-end application availability; STALE does not by itself indicate a fault; and an absent entry does not prove that no neighbor resolution occurred. Correlate a timestamped cache snapshot with route selection and packet evidence before drawing conclusions.

## Validation

Run from this directory:

```bash
python -m unittest -v test_neigh_summary.py
python -m py_compile neigh_summary.py test_neigh_summary.py
```

Seven tests use synthetic JSON objects and verify aggregation, missing fields, empty input, malformed shapes, and omission of identifiers. The validation note records the assistant-executed environment and CLI fixture boundary.

## Privacy and safety

Treat the original `ip -j neigh` file as sensitive: it may contain private IP addresses, MAC addresses, and interface names. Keep it local and review it before sharing. The summary omits those fields, but aggregate counts may still reveal network characteristics.

## References

- Linux ip-neighbour manual: https://man7.org/linux/man-pages/man8/ip-neighbour.8.html
- RFC 4861, Neighbor Discovery for IP version 6: https://www.rfc-editor.org/rfc/rfc4861
- RFC 826, An Ethernet Address Resolution Protocol: https://www.rfc-editor.org/rfc/rfc826
