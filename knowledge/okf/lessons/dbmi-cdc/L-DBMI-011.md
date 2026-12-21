---
type: "IDMC Lesson"
title: "PostgreSQL CDC prerequisites: logical WAL, a replication role, a dedicated publication, a capped slot"
description: "Set `wal_level=logical` (`ALTER SYSTEM SET wal_level='logical'`, then restart; logical is a superset of replica, so a physical streaming replica keeps streaming: check `pg_stat_replication`)."
tags: ["dbmi-cdc", "recipe"]
x-idmc-id: "L-DBMI-011"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# PostgreSQL CDC prerequisites: logical WAL, a replication role, a dedicated publication, a capped slot

Set `wal_level=logical` (`ALTER SYSTEM SET wal_level='logical'`, then restart; logical is a superset of replica, so a physical streaming replica keeps streaming: check `pg_stat_replication`). Leave free `max_replication_slots` and `max_wal_senders`. Create a `LOGIN REPLICATION` role with CONNECT, SELECT on the captured tables and USAGE + CREATE on the schema where DBMI writes its persistence table, plus a `pg_hba.conf` line `host replication <cdc_user> <agent-cidr> scram-sha-256`. `CREATE PUBLICATION <pub> FOR TABLE ...`, set each captured table `REPLICA IDENTITY FULL`, cap retention with `max_slot_wal_keep_size` (for example 8GB), and create the slot last. On a container, check that the compose command does not pin `wal_level`, snapshot the disk first, and verify `SHOW wal_level` after the restart.

# Evidence

flip proven on a preprod container with the streaming replica unaffected (2026-07-09); all prerequisites applied and CDC live (2026-09-26)[^evidence]

[^evidence]: Field evidence
