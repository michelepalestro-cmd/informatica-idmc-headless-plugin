---
type: "IDMC Lesson"
title: "Consolidate many warehouse databases into a few without copying data: Atomic RENAME TABLE, pause and repoint the writer, leave a read-only view at the old name"
description: "To fold 29 databases into six by purpose (bronze, silver, gold, site, ML, ops), count code references first (about 800 files named the existing databases, so the six kept their old names and only tables moved)."
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-088"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Consolidate many warehouse databases into a few without copying data: Atomic RENAME TABLE, pause and repoint the writer, leave a read-only view at the old name

To fold 29 databases into six by purpose (bronze, silver, gold, site, ML, ops), count code references first (about 800 files named the existing databases, so the six kept their old names and only tables moved). With Atomic databases a move is metadata only: pause the table's writer (cron, lane, publisher, IDMC task), `RENAME TABLE <old_db>.<t> TO <new_db>.<t>`, change dependent views, repoint the writer (for IDMC: the connection's schema or the task's target), resume, compare row counts, and keep a read-only view at the old name for 14 days, dropping it once `query_log` shows no reader. Generate the move, its undo and the per-table writer list from the live inventory, and rehearse on a scratch copy before the GO. A JDBC V2 profile or mapping only sees its connection's own database ([L-DQ-134](../dq-profiling/L-DQ-134.md)), so a consolidation also cuts the number of IDMC connections needed.

# Evidence

Plan for 1,648 kept tables; first phase 17 tables / 7.6 GB generated with undo, not yet run (2026-10-29)[^evidence]

[^evidence]: Field evidence
