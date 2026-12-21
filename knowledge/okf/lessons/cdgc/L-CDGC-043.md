---
type: "IDMC Lesson"
title: "Diagnose PARTIAL_COMPLETED profiling and exclude the failing table"
description: "If Data Profiling ends PARTIAL_COMPLETED, one table failed."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-043"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Diagnose PARTIAL_COMPLETED profiling and exclude the failing table

If Data Profiling ends PARTIAL_COMPLETED, one table failed. The observable job API exposes no error detail (MCC shows e.g. "3 objects discovered, 1 profiled, 2 failed"); `<agent_home>/apps/Data_Integration_Server/logs/s_cp_*_session.log` names the table. Causes seen: pgvector columns, a BigQuery column named `rows` (the generated profiling SQL chokes on it) and transient BigQuery 503s. Fix: add a "Profiling Filter Config" group that excludes the table (`Filter Type` Tables, `Filter Value` schema.table) to the Data Profiling type capability, PUT the source back and re-run Data Profiling only; the table stays in the catalog. The include form of that group uses `Filter Pivot` "Include Metadata".

# Evidence

Profiling re-runs completed after the excludes (2026-09-24); empty error detail on a 9-second failure (2026-07-09)[^evidence]

[^evidence]: Field evidence
