# ethtool

## Purpose
ethtool queries and configures Linux network-interface driver and hardware settings, including link state, speed, driver information, and packet offload features.

## Defensive uses
- Record interface driver and link information.
- Inspect checksum, segmentation, and receive offload settings.
- Explain differences between host captures and on-wire traffic.
- Compare supported features across virtual and physical interfaces.

## Safe starting point
Use query-only commands:
```bash
ethtool -i eth0
ethtool eth0
ethtool -k eth0
```
Replace `eth0` with an interface you own. These commands inspect driver information, link settings, and feature flags. Do not toggle features on a production interface for an observational exercise.

## Official resources
- Manual: https://man7.org/linux/man-pages/man8/ethtool.8.html
- Linux networking documentation: https://docs.kernel.org/networking/

## Limitations
Drivers and virtual NICs expose different feature sets. A feature marked fixed or unsupported cannot necessarily be changed. Record the environment before interpreting results.
