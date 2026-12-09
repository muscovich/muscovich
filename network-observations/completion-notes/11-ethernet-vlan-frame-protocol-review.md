# Ethernet and IEEE 802.1Q VLAN Protocol Research Review

**Review type:** Desk-based protocol research  
**Status:** Frame-format review completed; no live frame capture or switch configuration evidence collected.

## Scope

This review expands the existing Ethernet/VLAN lab with protocol interpretation and capture limitations. It does not claim that a tagged frame, VLAN ID, trunk, or access port was observed.

## Protocol findings

An Ethernet II frame begins with destination and source MAC addresses, followed by an EtherType field that identifies the encapsulated protocol. The payload and frame check sequence follow according to the link-layer framing and capture representation.

IEEE 802.1Q inserts a VLAN tag between the source MAC address and the encapsulated EtherType. The tag includes a Tag Protocol Identifier (commonly 0x8100 for an ordinary C-tag) and Tag Control Information. The TCI contains the Priority Code Point (PCP), Drop Eligible Indicator (DEI), and VLAN Identifier (VID).

The VLAN ID identifies the VLAN context carried by the tag. It does not, by itself, establish which hosts are members, what routing policy exists, or whether traffic is securely isolated.

Access and trunk are switch-port configuration concepts. An access port commonly presents untagged frames to an endpoint for one VLAN, while a trunk carries tagged traffic for multiple VLANs, subject to the switch configuration and any native/untagged VLAN behavior. A capture taken at an endpoint may therefore not expose the same frame representation seen on a trunk.

VLAN tags may be absent from a host capture because the endpoint is connected to an access port, because the capture point is elsewhere in the path, or because NIC/driver VLAN offload changes what packet-capture software receives. The absence of a visible tag is not evidence that the wider switched network has no VLAN segmentation.

## Defensive analysis considerations

- Treat VLAN IDs and port roles as topology evidence only when corroborated by authorised switch configuration or network documentation.
- A VLAN boundary is not a substitute for routing controls, firewall policy, access control, or monitoring.
- Avoid publishing internal MAC addresses, VLAN assignments, or topology details that could expose an organisation's network design.
- Capture hardware and offload settings should be recorded because they affect the interpretation of missing tags.

## Evidence still required

A live capture or authorised training PCAP is still required to record actual frame numbers, EtherTypes, tag presence, VLAN IDs, and capture interface details. Switch configuration evidence would be required to make claims about access/trunk mode or VLAN membership. No such findings are asserted here.

## Follow-up analysis

1. Inspect an authorised Ethernet capture and record the capture point.
2. Compare the Ethernet header with and without an 802.1Q tag.
3. Record EtherType, TPID, PCP, DEI, and VID where present.
4. Document whether VLAN offload or capture placement could explain missing tags.
5. Corroborate any topology interpretation with authorised switch documentation.
6. Redact private MAC addresses and internal VLAN assignments before publication.

## References

- IEEE 802.1Q-2022 - Bridges and Bridged Networks: https://standards.ieee.org/standard/802_1Q-2022.html
- IEEE 802.1Q overview: https://www.ieee802.org/1/pages/802.1Q.html
- Wireshark Ethernet display filter reference: https://www.wireshark.org/docs/dfref/e/eth.html
- Wireshark VLAN display filter reference: https://www.wireshark.org/docs/dfref/v/vlan.html
