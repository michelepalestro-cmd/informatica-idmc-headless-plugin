---
type: "IDMC Lesson"
title: "A bulk delete at the source reaches a BigQuery CDC target within about 2 minutes, as hard deletes"
description: "Standard apply turns source row deletes into deletes in the BigQuery target: the target tables carry no soft-delete or change columns, so after a purge the target holds the current state of the source (L-DBMI-026), whil…"
tags: ["dbmi-cdc", "perf"]
x-idmc-id: "L-DBMI-057"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A bulk delete at the source reaches a BigQuery CDC target within about 2 minutes, as hard deletes

Standard apply turns source row deletes into deletes in the BigQuery target: the target tables carry no soft-delete or change columns, so after a purge the target holds the current state of the source ([L-DBMI-026](../dbmi-cdc/L-DBMI-026.md)), while the change history stays reachable through APPENDS() and time travel ([L-DBMI-051](../dbmi-cdc/L-DBMI-051.md)). Measured: one 3-second DELETE of about 607,000 rows in 15 PostgreSQL tables (the largest 229,102 and 183,778 rows), replicated by two CDC tasks (12 tables on a 5-second cycle, 3 on a 15-minute cycle), left 14 target tables empty 75 s later and the last one (183,778 rows) empty 114 s later; the 15-minute task's cycle happened to fall in that window (its next apply came 15 minutes later), so allow up to one full cycle on a slow task. Reset a demo or a test the same way: purge at the source, wait for the slowest task's cycle, check the target row counts, then rebuild any layer that is truncated and reloaded from the target.

# Evidence

a source purge of about 607,000 rows in 15 tables: target counts read at +75 s and +114 s, 0 delete-marker columns on the 15 target tables (2026-10-08)[^evidence]

[^evidence]: Field evidence
