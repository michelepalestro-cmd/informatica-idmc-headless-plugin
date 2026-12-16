---
type: "IDMC Lesson"
title: "Tableau Hyper rejects NUMERIC with precision above 18: cast wide decimals to DOUBLE before a Tableau V3 target"
description: "A Tableau V3 target fed a NUMERIC/decimal column with precision above 18 fails, because Hyper's numeric type holds at most 18 digits."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-121"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-10"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-10"}]
stale_after: "2027-02-07"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau Hyper rejects NUMERIC with precision above 18: cast wide decimals to DOUBLE before a Tableau V3 target

A Tableau V3 target fed a NUMERIC/decimal column with precision above 18 fails, because Hyper's numeric type holds at most 18 digits. Cast the column to DOUBLE in the source query or an Expression (and declare the target field `double`), or reduce the precision to 18 or less; warehouse aggregates and measures can come back as wide decimals.

# Evidence

A publish of a wide NUMERIC column failed; it succeeded after the DOUBLE cast (2026-10-10)[^evidence]

[^evidence]: Field evidence
