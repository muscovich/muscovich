# Microsoft Sysmon

## Purpose
Sysmon is a Windows system service and device driver that records selected system activity to the Windows Event Log. It is commonly used as a source of endpoint telemetry for defensive monitoring.

## Defensive uses
- Understand process creation and network connection events.
- Learn how event IDs map to observable system behaviour.
- Practise filtering and correlating Windows event records.
- Build a small, documented lab telemetry baseline.

## Safe starting point
Read Microsoft's event documentation before installing or changing a configuration. On a test Windows machine, inspect the Sysmon Operational log in Event Viewer. Do not deploy unreviewed community configurations on a primary system.

## Official resources
- Sysinternals Sysmon: https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon
- Event reference: https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events

## Limitations
Sysmon records only configured event categories. Missing events do not prove that an activity did not occur; configuration, retention, permissions, and log collection matter.
