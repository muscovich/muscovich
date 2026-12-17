# Linux Socket and Firewall Correlation Lab

**Level:** Intermediate | **Estimated time:** 35-50 minutes  
**Focus:** Linux socket binding, nftables policy, interfaces, namespaces, evidence quality

## 1. Objective

Build a read-only inventory of local TCP listeners and UDP-bound sockets, then correlate selected endpoints with the host's visible nftables input policy. The aim is to distinguish configuration evidence from claims about actual reachability.

## 2. Research question

What can be concluded, and what remains unknown, when a listening socket is considered alongside its bind address, interface configuration, network namespace, and nftables rules?

## 3. Scope and safety

Use only a Linux host or VM you own or are authorised to inspect. All commands in this lab are read-only. Do not add, delete, flush, or reorder firewall rules; stop services; clear neighbour state; or probe external hosts. If permission is denied, record the limitation rather than attempting to bypass local policy.

Before publishing, redact local/public IP addresses, interface names where identifying, hostnames, process arguments, and other infrastructure details. Do not publish raw full rulesets.

## 4. Required tools

- Linux shell
- iproute2: `ip` and `ss`
- nftables command-line tool: `nft`, if present
- Python 3 (optional inventory helper)
- Optional: `systemctl`

## 5. Environment record

Run:

```bash
uname -a
cat /etc/os-release
ip -V
ss -V
python3 --version
nft --version
```

Record the exact versions. If a tool is unavailable, mark the corresponding part as not performed.

## 6. Method

### Step 1 - Map local interfaces

Run:

```bash
ip -br link
ip -br addr
ip -4 route show
ip -6 route show
```

Record interface state, address family, address/prefix (redacted in public notes), and whether loopback, physical, VPN, bridge, or container interfaces are present.

**Interpretation:** An interface marked UP is not proof of end-to-end connectivity. A route is a local forwarding decision, not proof that a remote destination is reachable.

### Step 2 - Inventory TCP and UDP endpoints

Run:

```bash
ss -lnt
ss -lnu
```

If process attribution is authorised and useful:

```bash
sudo ss -lntup
```

Record protocol, local address, port, and process attribution only when visible. UDP output represents bound sockets; UDP does not have TCP's LISTEN state or handshake.

Classify the bind address:
- Loopback: `127.0.0.1` or `::1`
- IPv4 wildcard: `0.0.0.0`
- IPv6 unspecified/wildcard: `::`
- Specific address: any other local address

Do not assume an IPv6 wildcard is dual-stack. That depends on socket options and system configuration.

### Step 3 - Read the nftables ruleset

If nftables is installed and you are authorised to inspect it, run:

```bash
sudo nft -a list ruleset
```

This is a listing operation. Record table, base-chain name, type, hook, priority, policy, relevant match expressions, verdicts, and whether counters exist. Avoid copying the full ruleset into public notes.

If permission is unavailable, record that fact. An empty visible ruleset or inactive nftables service does not establish that no other filtering mechanism is active.

### Step 4 - Correlate, without overclaiming

Choose up to three observed local endpoints. For each, record:
- protocol and local bind address;
- port;
- whether the bind is loopback, specific-address, or wildcard;
- relevant input-chain evidence, if any;
- whether the endpoint and rules are in the same network namespace;
- unresolved questions.

Use this evidence table:

| Endpoint (redacted) | Protocol | Bind class | Relevant firewall evidence | Conclusion strength |
|---|---|---|---|---|
| | | | | |

Use cautious labels such as "loopback-bound", "wildcard-bound", "rule appears relevant", or "unresolved". Do not label a service externally exposed based only on a socket listing.

### Step 5 - Check namespace visibility

Run:

```bash
ip netns list
lsns -t net
```

If authorised and needed, compare a known process namespace with:

```bash
sudo readlink /proc/PID/ns/net
```

Replace `PID` only with a process identified in your own inventory. Named namespaces are not the only namespaces that can exist. Container runtimes and other processes may use namespaces that are not listed by name.

### Step 6 - Optional Python inventory

The companion helper `tools/socket-inventory.py` runs read-only `ss` JSON queries and emits a privacy-conscious summary. Run:

```bash
python3 network-observations/tools/socket-inventory.py
```

By default, it classifies bind addresses without printing raw addresses or process identifiers. Use its explicit display options only when working locally and when the output will remain private. Compare its counts with the manual `ss` output; document any schema/version mismatch.

## 7. Interpretation cautions

- A listening socket is local configuration evidence, not proof of remote reachability.
- Wildcard binding means the socket is associated with all local addresses in that address family, subject to system and socket configuration.
- Firewall policy is evaluated through chains and hooks; one rule cannot always be interpreted in isolation.
- An accept verdict in one chain does not prove end-to-end reachability or override every other security control.
- Network namespaces can have distinct interfaces, routes, sockets, and firewall state.
- A process name is not proof that a process is benign or malicious.
- A snapshot can change immediately after collection.

## 8. Observation worksheet

```text
Date:
Distribution/kernel:
iproute2:
Python:
nftables:
Permissions available:

Interfaces (redacted):
Routes (redacted):

TCP listener count:
UDP bound socket count:
Loopback bindings:
Specific-address bindings:
Wildcard bindings:
Process attribution available:

nftables readable:
Tables:
Input base chains:
Policies:
Relevant rules (redacted):

Named namespaces:
Other namespace visibility:
Python helper counts:
Differences from manual output:

Correlation notes:
Limitations:
Follow-up questions:
```

## 9. Analysis questions

1. Why is a TCP listener different from a UDP-bound socket?
2. What does a wildcard bind establish, and what does it not establish?
3. Why should IPv4 and IPv6 bindings be recorded separately?
4. What does an nftables input hook process?
5. Why is a chain policy not a complete description of effective host reachability?
6. How can a container namespace make a host-level socket inventory incomplete?
7. What additional authorised evidence would be needed to establish reachability from a second machine?
8. Which statements in the write-up are direct observations, and which are interpretations?

## 10. Evidence and completion standard

This file is a procedure. It is not a report of a completed live experiment. Do not add socket counts, ports, process names, firewall policies, or namespace findings until actual local output has been collected. Synthetic examples and expected behaviour must be labelled as such.

## 11. References

1. [ss manual](https://man7.org/linux/man-pages/man8/ss.8.html)
2. [ip manual](https://man7.org/linux/man-pages/man8/ip.8.html)
3. [nftables project documentation](https://www.netfilter.org/projects/nftables/)
4. [nft manual](https://manpages.debian.org/nftables/nft.8.en.html)
5. [Linux network namespaces](https://man7.org/linux/man-pages/man7/network_namespaces.7.html)
6. [Python subprocess documentation](https://docs.python.org/3/library/subprocess.html)
