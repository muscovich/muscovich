# TShark

## Purpose
TShark is Wireshark's command-line packet analyser. It reads capture files, applies display filters, and exports selected protocol fields for scripting and repeatable analysis.

## Defensive uses
- Extract DNS queries, TCP flags, TLS metadata, and frame lengths from authorised captures.
- Produce consistent field-based summaries for research notes.
- Integrate packet analysis into Python workflows without manually opening a GUI.

## Safe starting point
Use a local sample capture:
```bash
tshark -r sample.pcapng -Y 'dns' -T fields -e frame.number -e ip.src -e dns.qry.name
```
The `-r` option reads a file, `-Y` applies a display filter, `-T fields` selects field output, and each `-e` names a field. Check field names against the installed version.

## Official resources
- Documentation: https://www.wireshark.org/docs/man-pages/tshark.html
- Display filter reference: https://www.wireshark.org/docs/dfref/

## Limitations
Field availability depends on protocol dissection and software version. Preserve the original capture and document filters so summaries remain reproducible.
