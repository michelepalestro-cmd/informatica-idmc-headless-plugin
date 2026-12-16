---
type: "IDMC Lesson"
title: "A new database host that holds the only copy of migrated data had no backup timer, one local backup on the same disk, and a backup worker that failed on the new table"
description: "A read-only critic of a migration found that the new target VM had no backup timer, one 85 GB local backup folder on the same disk as the data (never restore-tested), a backup worker that asserted exactly two tables and…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-123"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A new database host that holds the only copy of migrated data had no backup timer, one local backup on the same disk, and a backup worker that failed on the new table

A read-only critic of a migration found that the new target VM had no backup timer, one 85 GB local backup folder on the same disk as the data (never restore-tested), a backup worker that asserted exactly two tables and so failed once a third table existed, and a backup user without BACKUP grant on that table, while the legacy host was already being prepared for retirement. Rule: a migration target becomes 'safe to be the only copy' only after an off-host backup of every table has run and a restore drill passed; check the worker's own table list and the backup user's grants whenever a table is added.

# Evidence

0 backup timers; 85 GB backup on the data disk; worker failing on 3 tables vs an asserted 2 (2026-11-01)[^evidence]

[^evidence]: Field evidence
