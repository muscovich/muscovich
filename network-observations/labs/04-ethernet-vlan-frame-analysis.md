# Ethernet Frame and VLAN Tag Analysis

**Level:** Intermediate | **Estimated time:** 30-45 minutes
**Status:** Procedure and field guide prepared; no frame capture or VLAN configuration is claimed.

## Objective

Inspect Ethernet frame structure and determine whether a capture contains an IEEE 802.1Q VLAN tag. Understand what a local host capture can and cannot reveal about switching and VLAN segmentation.

## Safe scope

Use a capture from your own machine, a lab switch, or a training PCAP you are authorised to inspect. Do not change production switch configuration or connect devices to networks without permission. Do not publish private MAC addresses.

## Concepts

- Ethernet II frames carry destination and source MAC addresses followed by an EtherType and payload.
- IEEE 802.1Q inserts a VLAN tag containing a Tag Protocol Identifier and Tag Control Information.
- The VLAN ID is carried in the Tag Control Information field.
- Access ports and trunk ports handle VLAN membership differently.
- A host capture may not show a VLAN tag if the NIC, driver, switch, or capture point removes or hides it.
- A VLAN tag is not itself proof of a secure boundary; routing and filtering policy also matter.

## Required tools

- Wireshark
- Optional: tcpdump
- An authorised capture containing Ethernet traffic

## Procedure

1. Open an authorised Ethernet PCAP or capture traffic on your own interface.
2. Apply `eth` to inspect Ethernet frames.
3. Inspect the Ethernet II header: destination, source, and EtherType.
4. Apply `vlan` to look for tagged frames.
5. If a tag is present, record VLAN ID and priority information shown by Wireshark.
6. Compare tagged and untagged frame layouts.
7. Inspect a small number of frames only; do not infer the full switch configuration from a host capture.
8. Record capture interface, adapter, driver, and whether hardware VLAN offload may affect visibility.

## Observation worksheet

| Frame | Source/destination redacted | EtherType | VLAN tag present | VLAN ID |
|---|---|---|---|---|
| Not collected | | | | |

## Interpretation notes

An EtherType identifies the payload protocol carried after the Ethernet header. With 802.1Q tagging, the VLAN tag appears between the source MAC and the encapsulated EtherType. If no tag is visible, the capture point may be receiving untagged access-port traffic, or tagging may be hidden by offload or capture placement. Absence of a visible tag is not proof that the wider network has no VLANs.

## Questions

1. What is the role of EtherType?
2. Where does the 802.1Q tag appear in an Ethernet frame?
3. What does the VLAN ID represent?
4. Why might a host capture omit tags that exist on a trunk link?
5. Why is VLAN separation not equivalent to a complete security policy?

## Expected learning outcomes

You should be able to read basic Ethernet fields, recognise 802.1Q tagging, interpret a VLAN ID, and explain the limitations of endpoint packet captures.

## Result status

No PCAP was supplied. No VLAN tag, VLAN ID, switch port mode, or topology is claimed as observed.

## References

- IEEE 802.1Q - Bridges and Bridged Networks: https://standards.ieee.org/standard/802_1Q-2022.html
- Wireshark Ethernet display filter reference: https://www.wireshark.org/docs/dfref/e/eth.html
- Wireshark VLAN display filter reference: https://www.wireshark.org/docs/dfref/v/vlan.html
