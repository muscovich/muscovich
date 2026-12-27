# DHCPv6 Exchange Summary - Synthetic Validation

**Evidence class:** Assistant-executed unit tests and hand-authored synthetic JSON fixtures. No DHCPv6 server/client, live link, packet capture, or user device was accessed.

## Environment

- Python 3.13.5
- Linux container
- Standard library only

## Regression tests

Command:

```bash
python -m unittest -v
python -m py_compile dhcpv6_exchange_summary.py test_dhcpv6_exchange_summary.py
```

Result: 7 tests passed. Coverage includes a standard four-message exchange, Rapid Commit exchange, refusal to infer Rapid Commit when the option flag is absent, separate Renew/Rebind classification, out-of-order messages, grouping-key redaction, and malformed input rejection.

## CLI fixture

The CLI was run against a hand-authored JSON fixture containing two synthetic exchanges: one four-message Solicit/Advertise/Request/Reply exchange and one Rapid Commit Solicit/Reply exchange.

Observed fixture-derived aggregate output:
- Exchanges: 2
- Four-message Solicit exchange: 1
- Rapid Commit Solicit/Reply: 1
- SOLICIT: 2, ADVERTISE: 1, REQUEST: 1, REPLY: 2

The opaque fixture exchange keys were not present in the output. These are test fixture counts, not observations of a network or DHCPv6 service.

## Limitations and next evidence

The helper consumes analyst-normalised records and does not decode PCAP, validate DUID relationships, parse relay nesting, or prove address/prefix assignment. A next step is to use an authorised offline capture, normalise inner DHCPv6 message types and Rapid Commit option presence, then compare the summary with manual packet review. Redact DUIDs and local addressing before publishing any evidence.
