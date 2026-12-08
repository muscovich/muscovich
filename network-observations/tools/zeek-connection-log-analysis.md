# Zeek Connection Log Analysis Reference

**Purpose:** Explain a defensive workflow for reviewing Zeek connection metadata from an authorised PCAP or lab sensor.

## What Zeek records

Zeek is a network security monitoring platform. Its connection log, commonly named `conn.log`, records metadata about observed network connections. Depending on configuration and traffic visibility, useful fields include:

- `ts`: event timestamp
- `uid`: Zeek connection identifier
- `id.orig_h` and `id.orig_p`: originator address and port
- `id.resp_h` and `id.resp_p`: responder address and port
- `proto`: transport protocol
- `service`: identified application service, when detected
- `duration`: observed connection duration
- `orig_bytes` and `resp_bytes`: byte counts in each direction
- `conn_state`: connection-state summary
- `history`: observed connection-state events

These are metadata, not a complete record of application content.

## Safe offline workflow

Use a training PCAP or a capture from a system you own or are authorised to monitor. Do not run a sensor on a shared network without approval.

Check the version:

```bash
zeek --version
```

Process an offline capture in a dedicated output directory:

```bash
mkdir -p zeek-output
cd zeek-output
zeek -r ../authorised-lab.pcap
```

The exact log set depends on enabled Zeek scripts and observed traffic. Confirm that `conn.log` exists before analysing it.

If JSON logs are configured in your Zeek installation, use the JSON output setting documented by your installed version. Do not assume all installations use the same default log format.

## Inspect the connection log

For TSV logs, inspect the header and first records:

```bash
head -n 5 conn.log
```

For JSON logs, use jq:

```bash
jq -r '[.ts, .uid, .id.orig_h, .id.orig_p, .id.resp_h, .id.resp_p, .proto, .service, .duration, .conn_state] | @tsv' conn.log
```

The jq example applies only when each log record is JSON. If the file is TSV, use the TSV header and a suitable parser instead.

## Interpretation cautions

- A missing service label does not necessarily mean the connection is suspicious.
- Connection state depends on what Zeek observed at its sensor location.
- Asymmetric routing, packet loss, capture truncation, and sensor placement can affect logs.
- Byte counts are not necessarily application payload counts.
- A connection record is not proof of user identity or intent.

## Evidence worksheet

```text
Zeek version:
Capture source and authorisation:
Capture format:
Output format:
conn.log present:
Number of records:
Protocols observed:
Services identified:
Sensor/capture limitations:
Redaction performed:
```

## References

- Zeek documentation: https://docs.zeek.org/
- Zeek conn.log reference: https://docs.zeek.org/en/current/logs/conn.html
- Zeek offline analysis: https://docs.zeek.org/en/current/quickstart.html

**Evidence boundary:** This is an offline-analysis procedure. No PCAP was processed and no Zeek output is claimed.
