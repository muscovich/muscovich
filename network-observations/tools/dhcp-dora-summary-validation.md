# DHCPv4 DORA Summary - Synthetic Validation

**Evidence level:** Assistant-executed tests and a hand-authored synthetic JSON fixture. No packet capture, DHCP server, client lease, or user network was accessed.

## Environment

- Python 3.13
- Isolated execution container
- Python standard library only

## Unit tests

Command: `python -m unittest -v test_dhcp_dora_summary`

Result: **7 tests passed**.

Coverage:
1. Complete ordered DORA sequence.
2. Out-of-order messages are not classified as complete.
3. DHCPNAK is not treated as DHCPACK.
4. Distinct transaction IDs produce separate groups.
5. Transaction IDs and client hardware addresses are omitted from output.
6. Invalid records are rejected.
7. Non-array top-level input is rejected.

## CLI fixture

The CLI was run against a hand-authored JSON array containing one complete synthetic DORA exchange and one incomplete synthetic discovery. The helper returned two groups: one `complete_dora` and one `incomplete_discovery`. Aggregate message counts were DISCOVER 2, OFFER 1, REQUEST 1 and ACK 1.

These values describe only the synthetic fixture. The fixture did not originate from TShark, a PCAP, a DHCP client or a DHCP server.

## Limitations

The utility expects a normalised JSON array and does not parse PCAP or native TShark JSON. It is a coarse sequence heuristic, not a full DHCP state machine. No live DHCP experiment or network observation is claimed.
