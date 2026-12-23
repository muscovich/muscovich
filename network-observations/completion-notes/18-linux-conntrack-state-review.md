# Linux Conntrack State and Evidence Correlation Review

**Review type:** Desk-based protocol and tooling research  
**Status:** State semantics reviewed; no local ruleset, conntrack table, socket output, or packet capture was collected.

## Purpose

Clarify what Linux Netfilter connection tracking contributes to firewall analysis, and how its state labels differ from TCP's protocol states.

## Conntrack is tracking, not filtering

Netfilter connection tracking associates packets with tracked flows and maintains metadata about the original and reply directions. nftables rules can use that metadata in policy decisions, but conntrack itself is not a firewall verdict. A packet may be tracked and still be accepted or dropped by a separate ruleset.

The common nftables `ct state` values are:

| State | Interpretation |
|---|---|
| `new` | Traffic is associated with a flow for which Netfilter has so far seen packets in only one direction, including a valid initialisation sequence where applicable. |
| `established` | Netfilter has seen valid traffic in both directions. This is not identical to an application's health or a TCP socket's user-visible state. |
| `related` | Traffic is associated with an existing flow through a recognised expectation or related protocol condition. |
| `invalid` | The packet cannot be associated with a valid tracked flow according to the tracker. This label alone does not identify the cause. |
| `untracked` | The packet was explicitly exempted from connection tracking. |

These are conntrack classifications, not TCP states such as `SYN-SENT`, `ESTABLISHED`, or `TIME-WAIT`. UDP can also have conntrack entries despite having no TCP-style handshake.

## Interpreting an entry

The conntrack command can show original and reply tuples. The two tuples describe directions of the tracked flow; they are not two independent connections. Output may include addresses, ports, marks, and identifiers, so treat it as sensitive and redact it before sharing.

An `[ASSURED]` status flag is conntrack metadata, not proof that an application completed a transaction. Similarly, a visible entry is evidence of kernel tracking at the time of inspection, not proof that a firewall rule allowed the traffic or that a process handled it.

## Read-only inspection worksheet

On a Linux system you own, record tool and kernel context, then use read-only commands:

```bash
uname -r
nft --version
conntrack -V
sudo nft -a list ruleset
sudo conntrack -L -p tcp
sysctl net.netfilter.nf_conntrack_count
sysctl net.netfilter.nf_conntrack_max
ss -ant
```

Do not modify sysctls or firewall rules as part of this review. If conntrack tooling or permissions are unavailable, record that limitation rather than substituting guessed output. The count and maximum are host-wide counters whose interpretation depends on namespace and kernel context.

For a controlled loopback correlation exercise, the existing plan 14 procedure uses a service bound only to `127.0.0.1`. Record timestamps for the socket inspection, packet capture, and conntrack query, and compare only the same test port. A capture on `lo`, an `ss` socket, and a conntrack entry represent different observation points and should not be treated as interchangeable evidence.

## Common interpretation errors

- Equating `ct state established` with the TCP state machine's ESTABLISHED state.
- Treating `new` as synonymous with a SYN packet; connection tracking also handles non-TCP protocols.
- Assuming `related` means any traffic to a familiar service; it depends on tracked expectations or protocol relationships.
- Treating `invalid` as proof of malicious activity without checking capture truncation, asymmetric visibility, checksum handling, and protocol context.
- Assuming a missing conntrack entry proves no packet crossed the host; exemptions, namespace context, timing, and inspection permissions matter.
- Publishing unredacted conntrack output containing endpoint tuples or host-specific metadata.

## Evidence boundary and next step

This is a standards/tooling interpretation only. No host commands were run and no conntrack state was observed. The next evidence step remains the authorised loopback exercise in plan 14, with read-only firewall inspection and redacted output.

## References

- nftables wiki, Connection Tracking System: https://wiki.nftables.org/wiki-nftables/index.php/Connection_Tracking_System
- nftables wiki, Matching connection tracking stateful metainformation: https://wiki.nftables.org/wiki-nftables/index.php/Matching_connection_tracking_stateful_metainformation
- Linux kernel documentation, Netfilter Conntrack Sysfs variables: https://docs.kernel.org/networking/nf_conntrack-sysctl.html
- Netfilter conntrack-tools: https://www.netfilter.org/projects/conntrack-tools/
