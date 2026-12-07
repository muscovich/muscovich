# osquery

## Purpose
osquery exposes operating-system information through SQL-like tables. It can help learners understand processes, users, listening sockets, software inventory, and system configuration.

## Defensive uses
- Query inventory on a machine you own.
- Review process and listening-socket metadata.
- Compare host state over time in a controlled lab.
- Learn how endpoint telemetry can support investigations.

## Safe starting point
Use the interactive shell and begin with read-only inventory queries:
```sql
SELECT name, path FROM processes LIMIT 20;
SELECT address, port, protocol FROM listening_ports;
```
Table and column availability can vary by operating system and release; use `.schema` or the official table documentation.

## Official resources
- Documentation: https://osquery.io/
- Table reference: https://osquery.io/schema/

## Limitations
Queries reveal only the data exposed by the installed build and the current user's permissions. Avoid collecting personal or sensitive fields unnecessarily.
