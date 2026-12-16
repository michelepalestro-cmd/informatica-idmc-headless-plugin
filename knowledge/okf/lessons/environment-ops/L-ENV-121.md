---
type: "IDMC Lesson"
title: "A temporary bulk-load tweak (fsync off) stayed in force on the target tables after the load and nobody noticed"
description: "To speed a bulk load into a new ClickHouse target, a session created a temporary async-insert settings profile for the IDMC writer user and, at the same time, set `fsync_after_insert = 0, fsync_part_directory = 0` on tw…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-121"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A temporary bulk-load tweak (fsync off) stayed in force on the target tables after the load and nobody noticed

To speed a bulk load into a new ClickHouse target, a session created a temporary async-insert settings profile for the IDMC writer user and, at the same time, set `fsync_after_insert = 0, fsync_part_directory = 0` on two target tables. The profile was dropped eight minutes later; the table settings were never reverted, so the only copy of the migrated data was being written without fsync. Any performance change made for a load (table settings, profiles, server settings) must be listed with its undo and reverted in the same run; read back `SHOW CREATE TABLE` and `system.settings_profiles` afterwards. An independent read-only critic found it from the DDL history in `system.query_log`.

# Evidence

Profile created 21:34:26Z and dropped 21:42:25Z; table fsync settings still off the next morning (2026-10-31/11-01)[^evidence]

[^evidence]: Field evidence
