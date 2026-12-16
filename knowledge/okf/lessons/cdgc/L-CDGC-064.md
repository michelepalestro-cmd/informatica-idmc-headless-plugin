---
type: "IDMC Lesson"
title: "Classification is not profiling, and Auto Classification can infer nothing"
description: "CLAIRE classifies from names and metadata, so it also covers empty tables; profiling computes statistics from rows (`core.average`, `minValue`, `maxValue`, `distinctCount`, `nullPercentage`, `patternStatistics`, `inferr…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-064"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Classification is not profiling, and Auto Classification can infer nothing

CLAIRE classifies from names and metadata, so it also covers empty tables; profiling computes statistics from rows (`core.average`, `minValue`, `maxValue`, `distinctCount`, `nullPercentage`, `patternStatistics`, `inferredDataType`), so it covers only tables with data. Expect classified counts well above profiled counts. In another org, Auto Classification inferred nothing even with fresh profiles: curate manually ([L-CDGC-060](../cdgc/L-CDGC-060.md)).

# Evidence

2,582 of 3,136 columns classified vs 671 profiled (2026-06-28); 0 inferred (2026-09-24)[^evidence]

[^evidence]: Field evidence
