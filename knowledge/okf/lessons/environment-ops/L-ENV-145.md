---
type: "IDMC Lesson"
title: "Mutable columns in a replacing table's sort key fork entities when corrected, and a load-time version lets a worse re-ingest win"
description: "On a ClickHouse ReplacingMergeTree golden table whose ORDER BY included mutable attributes (locality, normalized address), correcting one of them did not update the row: it inserted a second live row under a new sort ke…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-145"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-19"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Mutable columns in a replacing table's sort key fork entities when corrected, and a load-time version lets a worse re-ingest win

On a ClickHouse ReplacingMergeTree golden table whose ORDER BY included mutable attributes (locality, normalized address), correcting one of them did not update the row: it inserted a second live row under a new sort key, with no error, and a 'plain count = FINAL count' check still passed because two different sort keys are not versions of each other. Separately, a version column set to the load time made a re-ingest of poorer data win the merge and replace better rows (a coordinate fill rate fell from 98.0 % to 97.4 %). Keep only immutable identity in the sort key, change identity as a new id plus an alias, gate on one row per entity id at FINAL, and version rows by data quality or source rank rather than load time. This matters for IDMC targets too: an upsert of a changed key column writes a fork.

# Evidence

a production warehouse feeding a golden table, 2026-07[^evidence]

[^evidence]: Field evidence
