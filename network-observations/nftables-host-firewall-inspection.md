# Linux Host Firewall Inspection with nftables

**Level:** Intermediate | **Estimated time:** 35-50 minutes  
**Focus:** Linux packet filtering, nftables rulesets, chains, hooks, policies, counters, defensive review

## 1. Learning objective

Inspect a Linux host firewall ruleset and explain how nftables tables, chains, hooks, priorities, policies, and rules influence packet handling. Use read-only commands and a controlled review process to identify what can and cannot be concluded from a ruleset.

This exercise does not change firewall configuration or attempt to bypass filtering.

## 2. Concepts

- nftables is the modern Linux packet-filtering framework.
- A table groups chains and related rules; it is not itself a firewall policy.
- A base chain is attached to a Netfilter hook such as input, output, or forward.
- Chain type and hook determine where packet processing occurs.
- A chain policy such as accept or drop applies when no rule gives a verdict in that base chain.
- Rules are evaluated in order within a chain.
- A rule can match interface, address, protocol, port, connection state, or other packet metadata.
- Counters can show packets and bytes matched since the counter was created or reset.
- An accept verdict in one chain does not necessarily mean no later hook or security control can affect the packet.
- Host firewall rules are only one part of a system's security posture.

## 3. Safe scope

Use a Linux system you own or are authorised to inspect. The lab is read-only: do not add, delete, flush, or reorder firewall rules. Do not run commands that disable the firewall or alter remote access. If you are connected to a remote machine, do not experiment with its firewall.

If nftables is unavailable, record that fact and inspect the firewall management method used by the distribution. Do not install or enable a firewall solely for this exercise.

## 4. Required tools

- Linux shell
- nftables command-line utility (`nft`), if installed
- Optional: `systemctl`, `iptables` compatibility inspection, and `ss`

## 5. Procedure

### Step 1 - Identify the environment

Run:

```bash
uname -a
nft --version
```

Record distribution/version and nftables version. If the command is unavailable, record it and do not treat that as evidence that the host has no firewall.

### Step 2 - Inspect service state without changing it

On systems using systemd, run:

```bash
systemctl is-active nftables
systemctl status nftables --no-pager
```

A service being inactive does not by itself prove that no nftables rules are loaded. Rules can be installed by other services or network-management components.

### Step 3 - Read the current ruleset

Run:

```bash
sudo nft list ruleset
```

This is a read-only listing operation. If permission is denied, record the error rather than trying to change privileges or policy beyond your normal authorised administration.

Review table names, chain names, chain types, hooks, priorities, policies, match conditions, verdicts, and counters. Do not publish the complete ruleset if it contains internal addresses or service details.

### Step 4 - Build a chain inventory

Create a small table from the ruleset:

| Table | Chain | Type | Hook | Policy | Purpose inferred from rules |
|---|---|---|---|---|---|
| | | | | | |

Do not infer a chain's purpose from its name alone. Use its hook, rules, and referenced sets to support the interpretation.

### Step 5 - Trace selected rule logic

Choose up to three rules and rewrite each in plain language. For each one, identify:
- Conditions that must match
- The packet direction or hook
- Any interface, protocol, address, or port constraints
- The resulting verdict (accept, drop, reject, jump, or goto)
- Whether a counter is present

Example of a generic rule interpretation: "For packets arriving on the external interface, if the protocol is TCP and the destination port is 22, apply the configured verdict." This is an explanation pattern, not a claim about the user's ruleset.

### Step 6 - Correlate with listening services

Run:

```bash
ss -lntup
```

Compare locally listening services with the firewall rules that appear relevant to inbound traffic. A listening socket does not prove that a remote host can reach it. Reachability can also depend on bind address, routing, firewall hooks, upstream filtering, and network topology.

Do not attempt connections from another device unless that device and the network are explicitly within your authorised lab scope.

### Step 7 - Optional counter review

If the ruleset already contains counters, record their displayed values and list the rules again after a normal, authorised local activity. Do not reset counters. Counter changes can help show that packets matched a rule, but they do not alone prove that a complete application connection succeeded or failed.

### Step 8 - Document limitations

Record whether the ruleset was complete, whether elevated read permission was available, whether another firewall manager may be involved, and whether container or virtualization rules may affect interpretation.

## 6. Observation table

| Item | Actual observation |
|---|---|
| Distribution/kernel | |
| nftables version | |
| nftables service state | |
| Ruleset readable? | |
| Tables present | |
| Input base-chain policy | |
| Output base-chain policy | |
| Forward base-chain policy | |
| Rules with counters | |
| Listening services reviewed | |
| Potentially relevant inbound rules | |
| Other firewall manager suspected? | |
| Evidence limitations | |

## 7. Analysis questions

1. What is the difference between a table and a base chain?
2. What does the input hook process compared with output and forward?
3. What happens when a packet reaches the end of a base chain without a matching verdict?
4. Why is a default accept policy not equivalent to "all services are reachable from the internet"?
5. Why does a listening socket not prove network reachability?
6. What is the difference between drop and reject?
7. Why should rule order be considered when interpreting a chain?
8. What can a rule counter establish, and what can it not establish?
9. Why might a host have firewall rules even when the nftables service appears inactive?
10. What additional evidence would be needed to assess whether a service is actually exposed?

## 8. Expected learning outcomes

You should be able to identify nftables tables and base chains, explain common hooks and policies, translate packet-match rules into plain language, and correlate firewall configuration with local listening sockets without overstating reachability.

## 9. Limitations and reporting standard

A ruleset listing is a snapshot. Rules may be managed by distribution tools, container runtimes, VPN software, or other services. Network namespaces can have separate rulesets. Firewall behavior can also depend on routing, connection tracking, interface configuration, upstream controls, and other security layers.

Do not infer internet exposure from a local ruleset alone. Do not change policy during this exercise. Keep internal IP addresses, interface names, and service details redacted in public notes where they could disclose sensitive infrastructure.

## 10. Suggested write-up

Record environment, exact read-only commands, chain inventory, interpretations of selected rules, socket correlation, limitations, and follow-up questions. Include only the minimum redacted rule excerpts needed to support the analysis.

## 11. Primary references

1. [Netfilter project - nftables documentation](https://www.netfilter.org/projects/nftables/)
2. [ nftables wiki - Quick reference](https://wiki.nftables.org/wiki-nftables/index.php/Quick_reference-nftables_in_10_minutes)
3. [Linux nft manual page](https://manpages.debian.org/bookworm/nftables/nft.8.en.html)
4. [Linux Netfilter hooks documentation](https://wiki.nftables.org/wiki-nftables/index.php/Netfilter_hooks)
5. [Linux ss manual page](https://man7.org/linux/man-pages/man8/ss.8.html)

---

**Research standard:** A firewall ruleset describes configured packet-processing logic. It does not, on its own, prove end-to-end reachability or establish that a host is secure.

## 12. Completion notes - analysis and evidence status

**Completion type:** Desk-based configuration and protocol analysis.  
**Execution status:** No nftables ruleset, service status, or socket output from the user's Linux device was supplied. No host configuration or firewall result is claimed.

### Analysis answers

1. **What is the difference between a table and a base chain?**  
   A table is a container for chains, sets, and related objects. A base chain is attached to a Netfilter hook and participates in packet processing at that point.

2. **What do input, output, and forward hooks process?**  
   Input handles packets destined for the local host, output handles packets generated by the local host, and forward handles packets routed through the host.

3. **What happens at the end of a base chain without a matching verdict?**  
   The chain's policy applies. A policy is configured on a base chain and is commonly accept or drop.

4. **Why is default accept not the same as internet reachability?**  
   Reachability also depends on whether a service is listening, its bind address, routing, upstream firewalls, network address translation, and other controls.

5. **Why does a listening socket not prove network reachability?**  
   The socket may be bound only to loopback or a specific interface. Packets may also be filtered or lack a route to the host.

6. **What is the difference between drop and reject?**  
   Drop silently discards a packet. Reject discards it while sending an error response where supported, which can provide the sender with an explicit failure indication.

7. **Why consider rule order?**  
   Rules are evaluated sequentially. A verdict or jump can change whether later rules in that chain are reached, so the same match condition can have different effects depending on position and control flow.

8. **What can a rule counter establish?**  
   It can show that packets or bytes matched a rule during the counter's lifetime. It does not prove application success, identify every sender, or establish that all relevant traffic was captured.

9. **Why can rules exist while the nftables service is inactive?**  
   Rules can be loaded by another manager or service, and service state does not necessarily reflect the current kernel ruleset.

10. **What additional evidence is needed to assess exposure?**  
    Correlate the listening socket and bind address with the relevant ruleset, routing, interface configuration, upstream controls, and an authorised connectivity test from a known lab host.

### Evidence-based conclusion

nftables applies ordered rules at Netfilter hooks. Correct interpretation requires identifying the chain type, hook, policy, match conditions, and verdicts. Socket inspection adds context but does not prove remote reachability. No conclusion about the user's host firewall policy or exposed services is made because its ruleset and socket output were not supplied.

**Follow-up:** Inspect the local ruleset with read-only commands, redact sensitive details, and add the actual chain inventory and socket correlation before marking the live inspection as executed.


## 13. Windows 11 alternative - Windows Defender Firewall inspection

The nftables sections above apply to Linux. Windows 11 uses Windows Defender Firewall rather than nftables. This read-only alternative examines firewall profile state, a small summary of enabled rules, and local listening sockets without changing policy.

### Step 1 - Inspect firewall profiles

Run in PowerShell:

```powershell
Get-NetFirewallProfile |
    Format-Table Name,Enabled,DefaultInboundAction,DefaultOutboundAction -AutoSize
```

Record the Domain, Private, and Public profile values that are present. A profile's default action is not a complete description of effective filtering; individual rules and other network controls also matter.

### Step 2 - Summarise enabled rules

```powershell
$rules = Get-NetFirewallRule -PolicyStore ActiveStore -Enabled True
$rules |
    Group-Object Direction,Action |
    Select-Object Name,Count |
    Format-Table -AutoSize
```

Inspect a limited sample of enabled rules:

```powershell
$rules |
    Select-Object -First 15 DisplayName,Direction,Action,Profile,PolicyStoreSourceType |
    Format-Table -AutoSize
```

This is a summary, not a full effective-policy audit. Rule display names alone do not establish which addresses, ports, programs, or services match. Do not disable, enable, or edit rules as part of this exercise.

### Step 3 - Inspect local listening sockets

```powershell
Get-NetTCPConnection -State Listen |
    Sort-Object LocalAddress,LocalPort |
    Format-Table LocalAddress,LocalPort,OwningProcess -AutoSize
```

This lists local TCP listeners. It does not prove that they are reachable from another device or from the internet. A socket bound to loopback, for example, is not equivalent to a listener bound to every interface.

### Step 4 - Interpret carefully

For a service of interest, correlate its listening address and port with the relevant firewall rule conditions. If the rule's port/program/address filters have not been inspected, mark the relationship as unknown rather than inferring it from the rule name.

Do not perform an external connectivity test unless the second device and network are explicitly yours or authorised for the lab. This exercise can be completed as a local configuration review.

### Windows evidence table

| Item | Evidence status |
|---|---|
| Firewall profile states | Not yet collected |
| Default inbound/outbound actions | Not yet collected |
| Enabled rule summary | Not yet collected |
| Listening TCP sockets | Not yet collected |
| Rule-to-socket correlation | Pending actual output |
| External reachability | Not tested; outside current scope |

### Analysis answers for the Windows alternative

1. **Why inspect profiles and rules separately?** Profiles provide broad defaults for network categories, while individual rules add scoped exceptions and conditions.
2. **Does an enabled inbound allow rule prove a service is exposed?** No. Its address, port, program, service, profile, interface, and remote-address filters matter, as do binding, routing, and upstream controls.
3. **Does a listening socket prove remote reachability?** No. It may be bound to loopback or a specific address, and firewall or network controls may still block access.
4. **What does a default inbound block action mean?** It describes the profile's default handling when no applicable allow rule changes the outcome; it is not a substitute for reviewing effective policy.
5. **Why avoid changing rules during this exercise?** The goal is observation and documentation. Modifying firewall policy can interrupt connectivity or reduce protection and is unnecessary for the learning objective.

**Evidence status:** Windows-native read-only procedure prepared. No firewall state, rule count, or listening port is claimed as observed until actual PowerShell output is supplied. This Windows alternative does not claim that nftables is installed or running on Windows.


## 14. Windows 11 execution evidence - user-supplied output

**Execution status:** Read-only PowerShell inspection performed by the user on 30 November 2026. The supplied output included firewall profiles and listening TCP sockets. No firewall rules listing was supplied.

### Firewall profile observations

| Profile | Enabled | Default inbound action | Default outbound action |
|---|---|---|---|
| Domain | True | NotConfigured | NotConfigured |
| Private | True | NotConfigured | NotConfigured |
| Public | True | NotConfigured | NotConfigured |

The profile output also showed `NotifyOnListen = True` for all three profiles. Firewall logging for allowed and blocked traffic was shown as disabled in the supplied profile output.

### Listening socket observations

The `Get-NetTCPConnection -State Listen` output showed listeners on:
- IPv4 wildcard address `0.0.0.0`
- IPv6 wildcard address `::`
- IPv4 loopback address `127.0.0.1`
- A specific private interface address (redacted)

Examples of ports in the supplied output included 135, 139, 445, 2179, 5040, 27036, and the dynamic RPC range entries shown in the output. The report does not map these ports to processes because the supplied command output did not include owning process IDs.

### Interpretation

All three Windows Defender Firewall profiles were reported as enabled. The default inbound and outbound actions were displayed as `NotConfigured`, not as explicit Allow or Block values. This means the supplied output does not establish the effective default action; policy may be inherited or determined by other policy configuration. It would be inaccurate to describe these values as an explicit default-deny policy based only on this output.

The socket listing distinguishes wildcard listeners from loopback listeners. A listener on `127.0.0.1` is bound to the local loopback interface. A listener on `0.0.0.0` or `::` is bound to all local IPv4 or IPv6 addresses respectively, but that alone does not prove that another device or the internet can reach it. Firewall rules, profile policy, routing, service configuration, and upstream network controls all affect reachability.

The supplied output did not include the enabled firewall rule inventory or the port/program/address filters attached to individual rules. Therefore, no conclusion is made about whether any particular listener is allowed inbound traffic. The process owning each listener was also not supplied.

### Evidence-based conclusion

The three Windows firewall profiles were enabled at the time of inspection. Their inbound and outbound default actions appeared as NotConfigured, so the effective policy requires further inspection. The host had a mixture of wildcard, loopback, and interface-specific TCP listeners. The evidence does not establish remote exposure or identify the processes behind those listeners.

### Evidence still outstanding

| Item | Status |
|---|---|
| Firewall profile state | Collected |
| Default action fields | Collected; values NotConfigured |
| Enabled firewall rule summary | Not supplied |
| Rule port/program/address filters | Not supplied |
| Listening TCP sockets | Collected |
| Owning process IDs | Not supplied |
| External reachability | Not tested |

**Privacy note:** Local IP addresses, host identifiers, and MAC addresses have been omitted. The port list is limited to representative values from the supplied output.
