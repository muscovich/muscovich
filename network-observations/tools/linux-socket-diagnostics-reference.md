# Linux Socket Diagnostics Reference

**Purpose:** Record a read-only workflow for correlating local listening sockets with processes and network configuration.

## Scope

Run these commands on a Linux system you own or are authorised to administer. The commands below inspect local state; they do not probe external systems or change firewall rules.

## Record environment

```bash
uname -a
ip -V
ss -V
```

## Inspect listening TCP sockets

```bash
ss -lnt
```

Options:

- `-l`: listening sockets
- `-n`: numeric addresses and ports
- `-t`: TCP sockets

Include process information where permitted:

```bash
sudo ss -lntp
```

The process column may be unavailable without elevated permission or may be restricted by system policy. Do not attempt to bypass managed-device restrictions.

## Inspect UDP sockets

```bash
ss -lnu
sudo ss -lnup
```

UDP does not have TCP's connection handshake or LISTEN state. Interpret the output as bound sockets and endpoints, not established TCP sessions.

## Inspect established TCP sessions

```bash
ss -nt state established
```

This is a point-in-time view. Short-lived connections may appear and disappear between commands.

## Correlate with interface and route state

```bash
ip -br addr
ip route
ip -6 route
```

Compare the local address and interface with the socket's local endpoint. A wildcard bind such as `0.0.0.0:PORT` means the socket is bound to all local IPv4 interfaces, subject to firewall and application behaviour. `[::]:PORT` is the IPv6 unspecified address; dual-stack behaviour depends on socket options and OS configuration.

## Interpretation cautions

- A listening socket does not prove that it is reachable from another machine.
- A process name is not proof that the process is benign or malicious.
- A socket can be bound to loopback only, a specific interface address, or a wildcard address.
- Firewall policy, routing, namespaces, and application authentication affect reachability.
- The output is a snapshot and may change immediately.

## Evidence worksheet

```text
Distribution and kernel:
iproute2 version:
ss version:
Command:
Listening TCP endpoints:
Bound UDP endpoints:
Established TCP endpoints:
Process attribution available:
Interface/route correlation:
Redaction performed:
Limitations:
```

## References

- ss manual: https://man7.org/linux/man-pages/man8/ss.8.html
- ip-address manual: https://man7.org/linux/man-pages/man8/ip-address.8.html
- ip-route manual: https://man7.org/linux/man-pages/man8/ip-route.8.html
- Linux network namespaces: https://man7.org/linux/man-pages/man7/network_namespaces.7.html

**Evidence boundary:** These are read-only diagnostic procedures. No local socket output from the user's machine is claimed.
