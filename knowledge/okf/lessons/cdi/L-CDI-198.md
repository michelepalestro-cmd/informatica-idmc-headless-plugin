---
type: "IDMC Lesson"
title: "Per-target row counts of a multi-target mapping are in transformationEntries"
description: "The activity-log entry of a mapping task with several targets reports one `successTargetRows` total, the sum over all targets."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-198"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Per-target row counts of a multi-target mapping are in transformationEntries

The activity-log entry of a mapping task with several targets reports one `successTargetRows` total, the sum over all targets. Per-table counts are in its sub-entry's `transformationEntries`: entries with `txType` TARGET carry `txName` (the table), `txInstanceName` (the transformation) and `successRows`. An insert target and an update target of the same table appear as `<table>` and `<table>_1`, so merge them by table. Two targets with the same table name in different datasets differ only by instance name, so map those by a naming hint such as Land/Raw/Stg. Log one lineage row per table, not one per task.

# Evidence

Five- and eleven-target mappings logged per table after the change (2026-09-30)[^evidence]

[^evidence]: Field evidence
