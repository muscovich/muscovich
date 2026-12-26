# DHCP DORA Protocol Research Review

**Review type:** Desk-based protocol research plus synthetic helper validation  
**Status:** Protocol review and synthetic helper validation completed; live capture and lease evidence not collected.

## Scope

This review expands the existing DHCP DORA lab with protocol-level interpretation and a small local aggregation helper. It does not claim that a DHCP exchange was captured or that any lease was obtained.

## Protocol findings

DHCP for IPv4 is based on the BOOTP message format and uses UDP. Clients normally use UDP source port 68 and servers use UDP source port 67. During initial configuration, a client that has no usable address can broadcast a DHCPDISCOVER. A server may respond with DHCPOFFER, identifying proposed configuration. The client can then send DHCPREQUEST to indicate which offer it is requesting, and the selected server confirms the lease with DHCPACK.

The transaction identifier is used to associate requests and replies. The client hardware address field and client identifier option can also help identify the client, but these values are sensitive and should be redacted from public research notes.

DHCP options carry configuration such as subnet mask, router, DNS server, lease duration, and server identifier. An offered router or DNS server is configuration data; its presence does not establish that the endpoint is reachable or functioning.

The initial DORA sequence is not the only DHCP exchange. Renewals and rebinding use different client states and may be unicast or broadcast depending on the state and timing. A capture started after initial configuration may therefore show a renewal or no DHCP traffic at all.

A DHCP relay agent can forward client messages between a client subnet and a server on another subnet. Analysts should distinguish the client-facing broadcast segment from the relay-to-server path and inspect relay-related fields where present.

## Defensive analysis considerations

- Unexpected DHCP servers can indicate misconfiguration or an unauthorised service; validate the network design before drawing conclusions.
- A DHCPOFFER is not proof that a client accepted the offer.
- Duplicate or conflicting offers require transaction-level correlation, not just counting packets.
- Client identifiers, MAC addresses, assigned addresses, and internal DNS/router details should be redacted before publication.
- Missing DORA packets may be a capture-timing issue rather than evidence that DHCP was not used.

## Local sequence summary helper

The repository now includes `tools/dhcp_dora_summary.py`, which consumes a JSON array of normalised DHCP event records. Each record contains frame number, DHCP transaction ID, client hardware address, and numeric DHCP message-type value. The helper groups records by transaction ID and client hardware address in memory, checks for DISCOVER/OFFER/REQUEST/ACK in increasing frame order, and reports aggregate outcome/message counts only.

Run it with:

```bash
python tools/dhcp_dora_summary.py events.json
cd network-observations/tools && python -m unittest -v test_dhcp_dora_summary
```

The helper does not parse PCAP or native TShark JSON. Map decoded fields into the documented input schema locally, verifying field names against the installed Wireshark/TShark version. Seven automated tests and a CLI exercise passed against hand-authored synthetic JSON fixtures in an isolated Python 3.13 container. The fixture-derived counts are documented in `tools/dhcp-dora-summary-validation.md`. No DHCP server/client, packet capture, lease, or live network was used.

This is an aggregate sequence heuristic, not a full DHCP state machine. It does not prove a lease was configured, interpret all options, or comprehensively classify renewal/rebinding. Validate important findings against packet-level details and endpoint configuration.

## Evidence still required

A live, authorised capture is still required to record actual frame numbers, transaction IDs, message types, option values, lease state, and local interface configuration. No such values are asserted in this review.

## Follow-up analysis

1. Capture an ordinary initial DHCP exchange in a disposable VM or authorised isolated lab.
2. Correlate messages using the transaction ID and client identity fields.
3. Compare DHCPACK options with the client's resulting interface and route configuration.
4. Record whether the capture shows initial configuration, renewal, or another DHCP state.
5. Redact identifiers and network details before publication.
6. Compare the helper's aggregate classification with manual packet-level review.

## References

- RFC 2131 - Dynamic Host Configuration Protocol: https://www.rfc-editor.org/rfc/rfc2131
- RFC 2132 - DHCP Options and BOOTP Vendor Extensions: https://www.rfc-editor.org/rfc/rfc2132
- RFC 3046 - DHCP Relay Agent Information Option: https://www.rfc-editor.org/rfc/rfc3046
- Wireshark DHCP display filter reference: https://www.wireshark.org/docs/dfref/d/dhcp.html
