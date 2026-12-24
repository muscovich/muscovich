# nftables and Conntrack Correlation Procedure

**Evidence level:** Procedure and desk analysis only. No firewall counters, conntrack entries, or packet results are included.

## Purpose

Correlate read-only nftables rules, socket state, and packet capture for a local service without changing firewall policy.

## Safe scope

Use a Linux host or disposable VM you own. Do not add, delete, flush, or reorder firewall rules. Restrict the service to loopback or a private lab interface.

## Procedure

1. Record the existing ruleset and sockets:
   `sudo nft -a list ruleset`
   `ss -lntup`
2. Start a loopback-only test service:
   `python3 -m http.server 8081 --bind 127.0.0.1`
3. Capture:
   `sudo tcpdump -i lo -nn -s 0 -w conntrack-correlation.pcap 'tcp port 8081'`
4. Request the service:
   `curl -v http://127.0.0.1:8081/`
5. Inspect:
   `ss -antp '( sport = :8081 or dport = :8081 )'`
   `sudo conntrack -L -p tcp 2>/dev/null | grep 8081 || true`
6. Stop capture and use Wireshark:
   - `tcp.port == 8081`
   - `tcp.flags.syn == 1`
   - `tcp.analysis.retransmission`
7. Compare timing between the handshake, socket state, conntrack entry, and any existing nftables counters.

## Read-only sysctl snapshot helper

The repository now includes `tools/conntrack_sysctl_summary.py`. It reads only these allowlisted files from `/proc/sys/net/netfilter`: `nf_conntrack_count`, `nf_conntrack_max`, `nf_conntrack_acct`, `nf_conntrack_events`, and `nf_conntrack_checksum`.

Run:

```bash
python tools/conntrack_sysctl_summary.py
```

For reproducible tests, pass a directory containing saved or synthetic key/value files. The helper does not enumerate conntrack entries, read endpoint tuples, or modify sysctls. Missing values remain unavailable, malformed values are reported, and a capacity ratio is omitted when the count/maximum pair is invalid. The ratio is a point-in-time count/max calculation, not a packet-loss, firewall-policy, or application-health metric.

Five unit tests passed against temporary synthetic files in an isolated Linux container. No real host sysctl values were read. See `tools/conntrack-sysctl-summary-validation.md`.

## Desk-based state review

A separate protocol review is available at [Linux Conntrack State and Evidence Correlation Review](18-linux-conntrack-state-review.md). It distinguishes Netfilter's `new`, `established`, `related`, `invalid`, and `untracked` classifications from TCP's own state machine, and documents the limits of conntrack entries and host counters.

The review is standards/tooling research only. No local commands or live traffic were collected. In particular, do not treat `ct state established` as equivalent to a TCP socket being in `ESTABLISHED`, or treat a conntrack entry as proof that an application accepted a request.

## Interpretation limits

A packet capture proves visibility at the capture point. A socket listing proves local endpoint state. A conntrack entry proves kernel tracking only if the platform exposes it. None alone proves that an application accepted or processed the request.

## References

- nftables connection tracking: https://wiki.nftables.org/wiki-nftables/index.php/Connection_Tracking_System
- nftables stateful metadata: https://wiki.nftables.org/wiki-nftables/index.php/Matching_connection_tracking_stateful_metainformation
- Linux conntrack sysctls: https://docs.kernel.org/networking/nf_conntrack-sysctl.html
- Linux conntrack netlink specification: https://docs.kernel.org/netlink/specs/conntrack.html
- nft man page: https://manpages.debian.org/bookworm/nftables/nft.8.en.html
- Linux ss: https://man7.org/linux/man-pages/man8/ss.8.html
- Wireshark TCP reference: https://www.wireshark.org/docs/dfref/t/tcp.html
