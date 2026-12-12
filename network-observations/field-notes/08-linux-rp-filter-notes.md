# Linux Reverse Path Filtering - Notes

**Entry type:** Defensive configuration reading notes  
**Evidence status:** No sysctl values were inspected or changed.

## Purpose
Reverse path filtering (rp_filter) is a Linux IPv4 mechanism intended to help validate whether the route back to a packet's source is consistent with the interface on which it arrived. Linux supports disabled, strict, and loose modes.

Strict mode can be unsuitable for some asymmetric or policy-routed networks. Loose mode checks whether the source is reachable through some interface. Actual behavior depends on kernel settings and related routing configuration.

## Review points
Read-only inspection can include:
- sysctl net.ipv4.conf.all.rp_filter
- sysctl net.ipv4.conf.default.rp_filter

Per-interface values should also be reviewed. Do not change these settings without understanding the host routing design and authorization.

## Defensive interpretation
Reverse path filtering is one control among several. It does not replace firewall policy, source validation at network boundaries, or monitoring. A value alone does not establish whether spoofed traffic can reach an application.

## Questions
1. What is the difference between strict and loose mode?
2. Why can asymmetric routing cause strict filtering issues?
3. How do all, default, and per-interface settings interact?
4. Why should IPv4 rp_filter not be generalized to IPv6?

## References
- Linux IP sysctl documentation: https://docs.kernel.org/networking/ip-sysctl.html
- RFC 3704: https://www.rfc-editor.org/rfc/rfc3704
