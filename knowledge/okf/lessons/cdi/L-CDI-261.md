---
type: "IDMC Lesson"
title: "BigQuery SQL in a lookup query: a CTE named like the returned column returns the whole row"
description: "BigQuery names are case-insensitive, so a CTE `r` and a column `R` collide and `R` resolves to the whole row of `r`."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-261"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# BigQuery SQL in a lookup query: a CTE named like the returned column returns the whole row

BigQuery names are case-insensitive, so a CTE `r` and a column `R` collide and `R` resolves to the whole row of `r`. Give CTEs names that are never column names (`res`, `cand`), and run every lookup query once in BigQuery before deploying the mapping.

# Evidence

A lookup query ending in `SELECT KEY, R FROM r` (CTE r, column R) returned a STRUCT per row instead of the text (2026-10-29)[^evidence]

[^evidence]: Field evidence
