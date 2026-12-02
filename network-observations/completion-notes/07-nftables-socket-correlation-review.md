# nftables and Listening Socket Correlation Review

**Level:** Intermediate | **Estimated time:** 35-45 minutes
**Status:** Read-only review procedure prepared; host ruleset evidence remains pending.

## Objective

Build an evidence-based inventory of a Linux host's nftables base chains and compare relevant inbound rules with locally listening sockets.

## Safe scope

Inspect only a Linux host you own or are authorised to administer. All commands below are read-only. Do not add, delete, flush, or reorder rules. Do not disable a firewall or change remote access.

## Procedure

1. Record uname -a and nft --version.
2. Check service state with systemctl is-active nftables where systemd is used.
3. Read the ruleset using sudo nft list ruleset.
4. Inventory each base chain's family, type, hook, priority, and policy.
5. Select up to three rules and translate each match expression and verdict into plain language.
6. Inspect listening sockets with ss -lntup.
7. Compare listening addresses and ports with relevant input-chain rules.
8. Record counters only if they already exist. Do not reset them.
9. Redact internal addresses, service names, and process details before publishing.

## Concepts

A table groups chains. A base chain attaches to a Netfilter hook. Rules are evaluated in order, and a chain policy applies when no rule gives a verdict in that base chain. An accept verdict in one chain does not guarantee that no later hook or separate control can affect the packet.

A listening socket is local application state, not proof of remote reachability. Bind address, route, firewall, upstream filtering, and network topology also matter.

## Chain inventory

| Family/table | Chain | Hook | Priority | Policy |
|---|---|---|---|---|
| Not collected | | | | |

## Socket correlation

| Local address/port | Process (redact if needed) | Relevant firewall rule | Conclusion |
|---|---|---|---|
| Not collected | | | |

## Questions

1. What is the difference between a table and a base chain?
2. What does a base-chain hook determine?
3. Why does an accept verdict in one chain not prove end-to-end reachability?
4. Why does a listening socket not prove a service is reachable from another host?
5. What can a rule counter prove, and what can it not prove?

## Result status

No nftables ruleset or socket listing was supplied. No firewall policy, open port, or host exposure finding is claimed.

## References

- nftables documentation: https://www.netfilter.org/projects/nftables/
- nft manual: https://manpages.debian.org/bookworm/nftables/nft.8.en.html
- ss manual: https://man7.org/linux/man-pages/man8/ss.8.html
- Netfilter hooks: https://wiki.nftables.org/wiki-nftables/index.php/Netfilter_hooks
