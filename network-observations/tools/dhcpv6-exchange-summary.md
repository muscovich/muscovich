# DHCPv6 Exchange Summary Helper

This standard-library utility summarises normalised DHCPv6 message events from a JSON array. It is an aggregate sequence aid, not a PCAP parser or complete DHCPv6 state machine.

## Input schema

Each record must contain:
- `frame_number`: non-negative packet/frame order value.
- `message_type`: numeric DHCPv6 message type (1–11).
- `exchange_key`: an opaque, capture-local grouping key assigned during local packet review. It should distinguish separate exchanges even if a transaction ID is reused.
- `rapid_commit`: optional Boolean; set true only when the Solicit includes the Rapid Commit option.

The helper intentionally accepts an opaque grouping key rather than treating the 24-bit DHCPv6 transaction ID as globally unique. Relay encapsulation must be decoded and the inner DHCPv6 message type normalised before input. Do not put DUIDs, addresses, or other identifying data in a public exchange key.

## Run

```bash
python tools/dhcpv6_exchange_summary.py events.json
cd network-observations/tools && python -m unittest -v test_dhcpv6_exchange_summary
```

## Output

The summary reports exchange totals, message-type totals and heuristic outcomes for:
- SOLICIT / ADVERTISE / REQUEST / REPLY.
- SOLICIT with Rapid Commit / REPLY.
- RENEW / REPLY and REBIND / REPLY.
- INFORMATION-REQUEST / REPLY and CONFIRM / REPLY.
- Release/Decline replies and incomplete/unmatched exchanges.

Opaque exchange keys are used only in memory and are not emitted. The helper does not emit DUIDs, addresses, ports, transaction IDs, or packet payloads.

## Interpretation limits

- The input must already be decoded and normalised; the utility does not read PCAP or native TShark JSON.
- The grouping key is supplied by the analyst. Incorrect grouping produces incorrect classifications.
- Sequence ordering is based on frame number, not protocol timers or full state-machine semantics.
- Relay-forward/relay-reply wrappers must be interpreted separately.
- A Reply does not by itself prove that an address/prefix was successfully installed or that a service is healthy.
- DHCPv6 also has exchanges not covered by the listed outcomes; these are retained as other/incomplete.
- Rapid Commit is only classified when the Solicit's option is explicitly represented by `rapid_commit: true`.

## References

- RFC 9915 (January 2026), DHCP for IPv6: https://www.rfc-editor.org/rfc/rfc9915.html
- IANA DHCPv6 Parameters Registry: https://www.iana.org/assignments/dhcpv6-parameters/
- RFC 4861, IPv6 Neighbor Discovery: https://www.rfc-editor.org/rfc/rfc4861
