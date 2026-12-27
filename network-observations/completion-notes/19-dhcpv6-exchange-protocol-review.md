# DHCPv6 Exchange Protocol Review

**Review type:** Standards-based protocol review plus synthetic helper validation  
**Status:** Desk research and synthetic validation completed; authorised capture evidence not collected.

## Scope

DHCPv6 uses message types and exchange patterns that differ from DHCPv4's DORA sequence. This note records the common four-message address/prefix acquisition flow, Rapid Commit, and several maintenance exchanges. It does not claim any DHCPv6 traffic or lease was observed.

## Exchange patterns

- Standard acquisition: SOLICIT (1), ADVERTISE (2), REQUEST (3), REPLY (7).
- Rapid Commit: a client includes the Rapid Commit option in SOLICIT and a supporting server may return REPLY directly. Do not infer this path from SOLICIT/REPLY alone; verify the option and server behavior.
- RENEW (5) and REBIND (6) are distinct client exchanges, generally answered by REPLY (7).
- CONFIRM (4) checks whether assigned addresses are appropriate on the current link.
- INFORMATION-REQUEST (11) requests configuration information without necessarily requesting address assignment.
- RELEASE (8), DECLINE (9), and other message types have their own semantics and should not be collapsed into DORA.

A DHCPv6 transaction ID is only a short transaction field, not a globally unique identifier. A capture may contain reuse. The accompanying summary helper therefore groups events using an opaque capture-local `exchange_key` assigned during local packet review, not the transaction ID alone.

## Defensive interpretation

- A REPLY is not proof that the client installed or can use an address/prefix.
- Distinguish address assignment (IA_NA), prefix delegation (IA_PD), and information-only exchanges by inspecting options.
- Relay-forward/relay-reply encapsulation can obscure the inner message; normalise inner DHCPv6 message types before using the helper.
- Rapid Commit requires explicit option evidence.
- DUIDs, IAIDs, addresses, prefixes and relay metadata can identify systems or reveal topology. Keep raw records local and publish only reviewed aggregates.

## Local helper and validation

The repository includes `tools/dhcpv6_exchange_summary.py`. It consumes an array of normalised JSON event objects with frame number, numeric inner message type, opaque exchange key, and optional Rapid Commit flag. It emits aggregate outcomes and message counts without echoing grouping keys.

Seven unit tests, Python compilation, and a CLI exercise passed in an isolated Linux container using hand-authored synthetic fixtures. The validation report is `tools/dhcpv6-exchange-summary-validation.md`. No PCAP, DHCPv6 endpoint, live link, or user device was used.

This remains a sequence heuristic. It does not parse captures, inspect option payloads, validate DUID/IAID relationships, or implement the full DHCPv6 state machine.

## Evidence still required

1. Use an authorised isolated lab capture containing a standard DHCPv6 exchange.
2. Identify inner DHCPv6 message types, transaction IDs, client/server identifiers, IA options, and any Rapid Commit option.
3. Assign distinct opaque exchange keys after checking transaction boundaries.
4. Compare helper output with manual packet review and endpoint address/prefix configuration.
5. Redact identifiers and topology before publishing evidence.

## References

- RFC 9915 (January 2026), DHCP for IPv6: https://www.rfc-editor.org/rfc/rfc9915.html
- IANA DHCPv6 Parameters Registry: https://www.iana.org/assignments/dhcpv6-parameters/
- RFC 4861, Neighbor Discovery for IP version 6: https://www.rfc-editor.org/rfc/rfc4861
