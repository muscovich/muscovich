# Conntrack Sysctl Summary - Synthetic Validation

**Evidence type:** Assistant-executed Python unit tests against temporary synthetic files. No host sysctl values or live conntrack table were read.

## Environment and method

- Python 3 in an isolated Linux container.
- Standard library only (`argparse`, `json`, `pathlib`, `unittest`).
- Five test cases create temporary directories containing hand-authored text values.

## Test coverage

1. Valid count/maximum ratio and optional accounting setting.
2. Missing files represented as unavailable (`null`), not zero.
3. Zero maximum handled without division.
4. Malformed integer reported without crashing the summariser.
5. Negative count rejected for ratio calculation rather than clamped or presented as valid capacity.

## Result

The assistant executed `python -m unittest -v` from the tool directory. All five tests passed:

```text
Ran 5 tests in 0.011s

OK
```

The values were generated solely by test fixtures. They are not measurements from a host, router, user device, or network.

## Limitations

- No test against a real `/proc/sys/net/netfilter` mount was performed.
- The percentage is only a snapshot ratio; it does not indicate packet loss, firewall decisions, or application health.
- Kernel configuration, namespace, permissions, and timing affect which values are available and how snapshots should be compared.
