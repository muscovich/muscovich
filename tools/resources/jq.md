# jq

## Purpose
jq is a command-line JSON processor. It is useful for filtering and summarising structured security logs without writing a full program.

## Defensive uses
- Extract fields from Wazuh or Suricata JSON events.
- Count event types in a local dataset.
- Normalise JSON output for repeatable analysis.
- Prepare redacted summaries for research notes.

## Safe starting point
Given a local JSON-lines file with one JSON object per line:
```bash
jq -r '.event_type // "unknown"' events.json
```
The expression prints `event_type`, substituting `unknown` when the field is absent or null. Check the input schema before relying on field names.

## Official resources
- Manual: https://jqlang.org/manual/
- Project: https://jqlang.org/

## Limitations
A transformation can silently omit fields if the schema differs. Keep the original evidence unchanged and record the jq expression used to create each derived output.
