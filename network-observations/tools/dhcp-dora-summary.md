# DHCPv4 DORA Sequence Summary

This local helper classifies initial DHCPv4 message sequences from a normalised JSON event array. It is intended for authorised captures or hand-authored synthetic fixtures.

## Input format

Each event is one JSON object with:
- `frame_number`: packet frame number, used to establish observed order.
- `xid`: DHCP transaction identifier.
- `client_hw_addr`: client hardware address (used only as an in-memory grouping key).
- `message_type`: numeric DHCP message-type option value: 1 DISCOVER, 2 OFFER, 3 REQUEST, 5 ACK, or 6 NAK.

The input is a JSON array. The helper does not parse PCAP files or raw TShark JSON. Map the relevant decoded fields from your installed Wireshark/TShark version into this small schema locally; field names can differ between dissector versions. Verify field availability with `tshark -G fields` and inspect only an authorised capture.

## Run

```bash
python dhcp_dora_summary.py events.json
python -m unittest -v test_dhcp_dora_summary
```

## Output and interpretation

The summary reports total transaction groups, aggregate message counts, and transaction outcomes:
- `complete_dora`: DISCOVER, OFFER, REQUEST and ACK all appear in increasing frame order.
- `request_nak`: a REQUEST and NAK are present, but no complete DORA sequence was found.
- `incomplete_discovery`: a DISCOVER exists but the full ordered sequence does not.
- `other_or_renewal`: no DISCOVER-based initial exchange was identified.

Multiple offers and retransmissions are tolerated as repeated stage observations. A group is keyed by transaction ID plus client hardware address, which are not emitted. Keep source event files private: assigned addresses, server identifiers, hostnames and DHCP options may reveal internal network information.

## Limitations

This is an aggregate sequence heuristic, not a full DHCP client/server state machine. It does not prove that an address was configured, test lease reachability, interpret all DHCP options, distinguish every renewal/rebinding case, or correlate relay-agent paths. A capture can start mid-exchange, lose packets, or contain reused transaction identifiers. The grouping key can also merge unusual overlapping exchanges if a client reuses the same XID before the earlier exchange is complete. Treat results as triage indicators and validate important conclusions against packet details and endpoint configuration.

## References

- [RFC 2131 - Dynamic Host Configuration Protocol](https://www.rfc-editor.org/rfc/rfc2131): message types, transaction identifier, client/server exchange.
- [RFC 2132 - DHCP Options and BOOTP Vendor Extensions](https://www.rfc-editor.org/rfc/rfc2132): DHCP message-type option and configuration options.
- [Wireshark DHCP display filter reference](https://www.wireshark.org/docs/dfref/d/dhcp.html): dissector fields; confirm names with the installed version.
