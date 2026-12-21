---
type: "IDMC Lesson"
title: "A CSV source fails with FR_3085 'null character' on empty fields"
description: "A flat-file source can fail with FR_3085 'null character' when fields are empty."
tags: ["connections", "gotcha", "FR_3085"]
x-idmc-id: "L-CONN-066"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A CSV source fails with FR_3085 'null character' on empty fields

A flat-file source can fail with FR_3085 'null character' when fields are empty. Have the file writer put a placeholder such as `(blank)` in empty cells and convert it back with NULLIF in the staging SQL.

# Evidence

The lane then ran 189 rows per file (2026-09-24)[^evidence]

[^evidence]: Field evidence
