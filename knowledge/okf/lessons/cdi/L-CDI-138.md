---
type: "IDMC Lesson"
title: "Logic parity and frozen parity give both engines the same input"
description: "- **Logic parity:** point the shadow raw views at the live raw tables, so the new engine reads exactly what the old one read."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-138"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Logic parity and frozen parity give both engines the same input

- **Logic parity:** point the shadow raw views at the live raw tables, so the new engine reads exactly what the old one read. - **Frozen parity:** snapshot the raw tables into a dataset, build a reference with the same SQL (`CREATE OR REPLACE TABLE AS`, in topological order), run the new engine on the snapshot, and compare as multisets. Frozen parity separates logic differences from data arriving mid-run. Keep text formats byte-identical where consumers parse them (e.g. `%.2f` numerics, ISO timestamps).

# Evidence

23/23 outputs row-for-row identical before a cutover[^evidence]

[^evidence]: Field evidence
