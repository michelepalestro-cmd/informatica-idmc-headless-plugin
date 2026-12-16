---
type: "IDMC Lesson"
title: "A 'Pre SQL' TRUNCATE runs before the source is read: a failed read leaves the target empty"
description: "The full-reload switch for JDBC V2 targets, the runtime attribute `Pre SQL` = `TRUNCATE TABLE <t>` (L-CDI-171, L-CONN-056), executes when the session starts, before the reader has fetched a row."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-208"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A 'Pre SQL' TRUNCATE runs before the source is read: a failed read leaves the target empty

The full-reload switch for JDBC V2 targets, the runtime attribute `Pre SQL` = `TRUNCATE TABLE <t>` ([L-CDI-171](../cdi/L-CDI-171.md), [L-CONN-056](../connections/L-CONN-056.md)), executes when the session starts, before the reader has fetched a row. If the source login or object then fails (a renamed or retired database role, a dropped table, a network drop), the task ends in error with the target already empty, and whatever refreshes from it next (materialized views, BI extracts, dashboards) publishes empty results until a good run. A failed read should leave the last good data in place: (1) load a stage table and swap or rename it in only after a successful run (post-SQL did not run when the read failed; verify this on your connector); or (2) use a key-sync mirror (upsert every source row, then delete target keys missing from the source) whose deletes run only after a successful read, guarded by a count gate that skips the deletes when the source returns 0 rows or far fewer than the target holds ([L-CDI-091](../cdi/L-CDI-091.md)). Never use key-sync deletes on append-history targets ([L-CDI-199](../cdi/L-CDI-199.md)). Prove the design by pointing a scratch copy at a source object that does not exist: the task must fail and the target must keep its rows. Before retiring or renaming a database role, list every connection that logs in as it ([L-CONN-011](../connections/L-CONN-011.md)).

# Evidence

A source-login failure made every landing task of one mirror lane fail after its Pre SQL truncate had already run; the next hourly downstream refresh published empty marts and 5 dashboard charts showed no results for about 4.5 h (2026-09-26). After the redesign as key-sync mappings (parity 0/0), a scratch task aimed at a missing table ended state 3 'Object [...] not found' and the target kept its 822 rows (2026-09-30)[^evidence]

[^evidence]: Field evidence
