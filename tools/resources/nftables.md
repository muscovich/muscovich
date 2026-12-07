# nftables

## Purpose
nftables is the Linux packet-filtering framework used to configure firewall rules for IPv4, IPv6, and other protocol families.

## Defensive uses
- Read and document the active ruleset.
- Understand tables, chains, hooks, and rule counters.
- Compare firewall policy with local listening sockets.
- Learn how stateful filtering is represented.

## Safe starting point
Begin with read-only inspection:
```bash
sudo nft list ruleset
```
Record table and chain names, chain hooks, policies, and counters. Do not apply or flush rules on a machine whose connectivity you rely on.

## Official resources
- Project documentation: https://netfilter.org/projects/nftables/
- nft manual: https://manpages.debian.org/nftables/nft.8.en.html

## Limitations
Ruleset output may reveal internal network design. Redact addresses and host-specific details before sharing. A ruleset snapshot does not show every upstream firewall or cloud control.
