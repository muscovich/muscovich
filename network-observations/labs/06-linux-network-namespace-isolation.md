# Linux Network Namespace Isolation

**Level:** Intermediate | **Estimated time:** 40-60 minutes
**Status:** Lab procedure and expected behaviour documented; no namespace was created or tested by this commit.

## Objective

Understand how Linux network namespaces isolate network devices, addresses, routes, and sockets. Inspect a disposable namespace without connecting it to external networks.

## Safe scope

Use a Linux VM you own or are authorised to administer. The procedure creates only a temporary, isolated namespace and a loopback interface. It does not create external connectivity, alter the host's existing routes, or inspect other users' traffic. Remove the namespace when finished.

## Concepts

- A network namespace provides a separate network stack view.
- Interfaces, routes, firewall rules, and sockets are scoped to a network namespace.
- Each namespace has its own loopback device.
- A process can execute within a namespace using `ip netns exec`.
- Namespace isolation is not a complete security boundary for all kernel resources.

## Required tools

- Linux
- iproute2 (`ip`)
- `ss`
- Optional: `unshare`

## Procedure

1. Record the existing namespace list with `ip netns list`.
2. Create a uniquely named disposable namespace:
   `sudo ip netns add lab-ns`
3. Bring up its loopback interface:
   `sudo ip -n lab-ns link set lo up`
4. Inspect interfaces and routes:
   `sudo ip -n lab-ns -br addr`
   `sudo ip -n lab-ns route show`
5. Compare socket views:
   `sudo ip netns exec lab-ns ss -lntup`
   `ss -lntup`
6. Run a harmless loopback ping inside the namespace:
   `sudo ip netns exec lab-ns ping -c 2 127.0.0.1`
7. Confirm that the namespace has no external route or veth connection.
8. Remove the temporary namespace:
   `sudo ip netns delete lab-ns`
9. Verify cleanup with `ip netns list`.

## Observation worksheet

| Check | Result |
|---|---|
| Namespace created | Not run |
| Interfaces visible inside namespace | Not collected |
| Route table inside namespace | Not collected |
| Loopback test | Not run |
| Socket view difference | Not collected |
| Namespace removed | Not verified |

## Interpretation notes

A newly created namespace begins with its own network context. Bringing up loopback enables local communication within that namespace, but does not provide an external route. The host's ordinary interfaces and routes remain outside the namespace. A veth pair and routing/NAT configuration would be needed for connectivity to another namespace or network; those extensions are intentionally outside this isolated exercise.

## Questions

1. Which network objects are isolated by a network namespace?
2. Why must the namespace's loopback interface be brought up?
3. Why should a new namespace have no external route in this exercise?
4. How does `ip netns exec` change the command's network context?
5. Why is a network namespace not equivalent to a complete virtual machine?

## Expected learning outcomes

You should be able to explain namespace-scoped network state, inspect an isolated routing and socket view, and clean up a temporary lab namespace safely.

## Result status

No namespace creation, command output, ping result, or cleanup verification was performed by this commit. Run the steps locally before recording execution evidence.

## References

- ip-netns manual: https://man7.org/linux/man-pages/man8/ip-netns.8.html
- network_namespaces(7): https://man7.org/linux/man-pages/man7/network_namespaces.7.html
- ip-link manual: https://man7.org/linux/man-pages/man8/ip-link.8.html
