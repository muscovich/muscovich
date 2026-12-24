# Read-only Conntrack Sysctl Summary Helper

A small Python standard-library utility for summarising selected local Netfilter conntrack sysctl values. It reads only five named files under `/proc/sys/net/netfilter` (or a supplied fixture directory) and does not change kernel settings.

## Usage

```bash
python tools/conntrack_sysctl_summary.py
python tools/conntrack_sysctl_summary.py /path/to/saved-sysctl-snapshot
```

The output reports `nf_conntrack_count`, `nf_conntrack_max`, accounting/events/checksum settings, and a count-to-maximum percentage when both capacity values are valid. Missing values remain `null`; malformed or unreadable values are identified by exception type. No connection tuples, addresses, ports, or process details are read.

## Interpretation

The percentage is a point-in-time arithmetic ratio, not a prediction of exhaustion, a packet-loss measurement, or proof of firewall/application behaviour. Sysctl values can change between reads. A non-positive maximum or negative count makes the ratio undefined. The kernel documentation describes `nf_conntrack_count` as the number of allocated flow entries and `nf_conntrack_max` as the maximum allowed entries; namespace and kernel context should be recorded when comparing snapshots.

## Validation

Run the synthetic filesystem tests:

```bash
python -m unittest -v
```

Tests create temporary files with hand-authored values. They do not read or modify the host's actual conntrack table or sysctl configuration. See `conntrack-sysctl-summary-validation.md`.

## Safety and limitations

This is read-only and uses a strict file allowlist. Run it only on a Linux system you own or are authorised to inspect. The helper does not enumerate flows, expose endpoint identifiers, change sysctls, or install firewall rules. Missing files may simply mean the kernel feature is unavailable or not exposed in that environment.

## References

- Linux kernel, Netfilter Conntrack Sysfs variables: https://docs.kernel.org/networking/nf_conntrack-sysctl.html
- Linux kernel, conntrack netlink specification: https://docs.kernel.org/netlink/specs/conntrack.html
