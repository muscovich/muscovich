# iproute2

## Purpose
iproute2 provides Linux networking utilities, including `ip` and `ss`, for inspecting interfaces, addresses, routes, neighbours, and sockets.

## Defensive uses
- Document interface state and MTU.
- Inspect routing decisions and neighbour-cache entries.
- Identify listening sockets on a local host.
- Compare network namespace state in an isolated lab.

## Safe starting point
Use read-only commands:
```bash
ip -br link
ip -br address
ip route
ip neigh
ss -lntup
```
Record the host and namespace context. Some socket details require elevated privileges; do not change routes or interface state during an observation-only review.

## Official resources
- iproute2 project: https://www.kernel.org/pub/linux/utils/net/iproute2/
- ip manual: https://man7.org/linux/man-pages/man8/ip.8.html
- ss manual: https://man7.org/linux/man-pages/man8/ss.8.html

## Limitations
Output depends on privileges, namespace, kernel, and distribution. Redact addresses and process details before publishing.
