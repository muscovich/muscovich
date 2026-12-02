# PCAP Summary Parser - Extended Test Plan

**Level:** Intermediate | **Estimated time:** 40-60 minutes
**Status:** Test plan and acceptance criteria prepared; new implementation tests remain pending.

## Objective

Extend the existing PCAP summary utility safely by defining repeatable tests for malformed records, IPv4 header variations, and unsupported input. Preserve the tool's documented boundaries rather than silently claiming support for PCAPNG, IPv6, or VLAN decoding.

## Scope

Use synthetic byte fixtures created locally. Do not use real network captures containing other people's traffic or sensitive payloads. The existing parser is a teaching utility, not a forensic replacement for Wireshark.

## Current documented scope

The existing tool supports classic PCAP, Ethernet link type, IPv4, and TCP/UDP/ICMP protocol counts. The repository validation notes already describe synthetic tests for endianness, timestamp precision, short files, PCAPNG magic, unsupported link types, and truncated packet records.

## Additional test cases

1. Truncated Ethernet header: reject or report the malformed frame without an unhandled exception.
2. Truncated IPv4 header: reject or count as malformed according to a documented policy.
3. IPv4 header with options (IHL greater than 5): locate the protocol field correctly and do not assume a fixed 20-byte header for payload parsing.
4. Invalid IPv4 version or IHL: reject the record safely.
5. Fragmented IPv4 packet: document whether protocol counting uses the IPv4 protocol field and whether fragment status is reported.
6. Zero-length packet record: handle consistently.
7. Captured length greater than original length: validate according to the PCAP record semantics.
8. Large packet record: ensure length checks happen before allocating or reading unbounded data.

## Suggested test structure

Use Python unittest and temporary files. Keep fixture builders small and deterministic. Each test should assert one behaviour and include a descriptive name. Avoid embedding real IP addresses or packet payloads from a live network.

Example test skeleton:

~~~python
import unittest

class ParserBoundaryTests(unittest.TestCase):
    def test_short_ethernet_frame_is_handled(self):
        # Build a valid PCAP header with a deliberately short frame.
        # Assert the documented malformed-frame behaviour.
        self.fail("Implement fixture and expected assertion")

if __name__ == "__main__":
    unittest.main()
~~~

The deliberate fail is a placeholder, not a passing test. Replace it with a fixture and assertion before reporting the test as complete.

## Acceptance criteria

- Every supported input format has at least one positive test.
- Every unsupported format has a deterministic rejection test.
- Truncated input never causes an uncontrolled traceback.
- Parser output clearly distinguishes total records from classified protocol counts.
- Unsupported features are documented rather than silently misclassified.
- CLI behaviour and exit codes are tested separately from the parser function.
- Tests run offline and do not open network sockets.

## Result status

This commit records the test plan only. No new tests were executed and no parser behaviour is claimed beyond the existing validation-notes.md evidence.

## References

- PCAP file format overview: https://wiki.wireshark.org/Development/LibpcapFileFormat
- Python struct: https://docs.python.org/3/library/struct.html
- Python unittest: https://docs.python.org/3/library/unittest.html
- Wireshark User's Guide: https://www.wireshark.org/docs/wsug_html_chunked/
