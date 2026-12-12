# NTP and Event Time Correlation - Notes

**Entry type:** Systems and protocol reading notes  
**Evidence status:** No NTP traffic or host clock state was inspected.

## Why time matters
Network investigations correlate packet captures, system logs, endpoint telemetry, and service records. NTP helps synchronize clocks, but accuracy depends on configuration, upstream sources, network conditions, and client discipline.

NTP uses timestamps and exchange calculations to estimate offset and delay. A host clock can be synchronized while individual log sources still have buffering, timezone, or timestamp-format differences.

## Defensive analysis notes
- Record timezone and clock source when possible.
- Distinguish event time from log ingestion time.
- Avoid treating timestamps from unsynchronized systems as exact ordering.
- Large clock steps can complicate correlation.
- NTP traffic alone does not prove correct synchronization.

## Questions
1. What are NTP offset and delay?
2. How does stratum relate to the synchronization hierarchy?
3. Why can clock skew create misleading event sequences?
4. What evidence is needed to assess synchronization quality?

## References
- RFC 5905: https://www.rfc-editor.org/rfc/rfc5905
- RFC 8633: https://www.rfc-editor.org/rfc/rfc8633
- chrony documentation: https://chrony-project.org/documentation.html
