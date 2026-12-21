---
type: "IDMC Lesson"
title: "Change every live writer of a table, re-import and read back, and refresh the generator's schema before a swap"
description: "After consolidation, the same table can be written by an old per-table task in one lane and a new multi-target mapping in another."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-197"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Change every live writer of a table, re-import and read back, and refresh the generator's schema before a swap

After consolidation, the same table can be written by an old per-table task in one lane and a new multi-target mapping in another. A rule changed in only one of them silently comes back the next time the other runs: a fixed dedupe key was overwritten by the older logic 3 hours later, when the full lane ran. Before changing a transformation rule, list every task or mapping whose targets include the table (the plan's target lists, the lanes and task-level schedules), change them all, then run each lane once and check the output. A spec patch is not a fix: re-import the mapping (OVERWRITE, same GUID), export it again and compare (for example the md5 of the exported IMF) with what you meant to ship. Change the rule in every target of a multi-target mapping too: a cleanse rule changed in only one of two targets made two downstream passes flip a value back and forth. A swap import of a proven mapping into the live project can create a second mapping of the same name beside the scratch copy (another folder and id): create the live mapping task on the live mapping's id, never repoint or reuse the scratch task. Refresh the generator's column list from INFORMATION_SCHEMA immediately before every build and swap, and diff source against target columns, not only rows: a cached schema that predated one column produced a mapping that wrote NULL into it, and parity had passed because the column was absent on both sides ([L-CDI-141](../cdi/L-CDI-141.md)). If a controller re-creates warehouse views from its own plan after every run, a direct CREATE OR REPLACE is reverted at the next run: change the plan's DDL.

# Evidence

The old key reappeared after a full-lane run; fixed by patching the second writer (2026-09-30); a NULL key column caught 18 min after a swap and rolled back, a same-name second mapping after a swap import, and a view fix that survived only after the plan DDL changed (2026-09-30 to 2026-10-03)[^evidence]

[^evidence]: Field evidence
