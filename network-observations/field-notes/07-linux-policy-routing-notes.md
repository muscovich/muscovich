# Linux Policy Routing - Study Notes

**Entry type:** Linux networking notes  
**Evidence status:** No routing policy was changed or tested.

## Core model
Linux routing decisions can use more than the destination prefix. Policy routing supports multiple routing tables and rules that select a table based on attributes such as source address, incoming interface, packet mark, or other supported selectors.

The ip rule command inspects rules; ip route inspects route tables. The main routing table is not necessarily the only table involved in a route decision.

## Read-only review examples
- ip rule show
- ip route show table main
- ip route show table all
- ip route get 192.0.2.10

The example destination is reserved for documentation. A real route lookup should use an address appropriate to an authorized lab.

## Defensive relevance
Unexpected policy rules can explain asymmetric routing, source-address selection, or traffic leaving through an unexpected interface. Changes should be compared with approved host configuration rather than assumed malicious.

## Questions
1. How does rule priority affect lookup order?
2. What is the role of the local routing table?
3. How can source-based routing affect return traffic?
4. Why can route output alone fail to explain a decision?

## References
- ip-rule(8): https://man7.org/linux/man-pages/man8/ip-rule.8.html
- ip-route(8): https://man7.org/linux/man-pages/man8/ip-route.8.html
- Linux networking documentation: https://docs.kernel.org/networking/
