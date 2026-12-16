---
type: "IDMC Lesson"
title: "Catalog-source Data Profiling of BigQuery fails with no message, even on a connection that Data Profiling profiles fine"
description: "The Data Profiling capability of a Google BigQuery catalog source ended FAILED (Data Profiling Task and Task Progress Tracker, no message in the job tree, no profiling session on the agent) with Sampling Type All Rows a…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-184"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog-source Data Profiling of BigQuery fails with no message, even on a connection that Data Profiling profiles fine

The Data Profiling capability of a Google BigQuery catalog source ended FAILED (Data Profiling Task and Task Progress Tracker, no message in the job tree, no profiling session on the agent) with Sampling Type All Rows and with Limit N Rows, before and after the connection's retry attributes were filled ([L-DQ-110](../dq-profiling/L-DQ-110.md)), while Data Profiling profiles on the same connection and tables completed and a PostgreSQL catalog source on the same agent profiled 179 of 189 columns. The BigQuery scanner stores STRING columns without a length and parameterized NUMERIC columns as the type string 'NUMERIC(18, 4)' without length or scale; a catalog-driven mapping generation may parse those nulls (unproven). Profile BigQuery with Data Profiling profiles over REST, keep catalog profiling for databases that complete, and send the job ids in a vendor case.

# Evidence

3 catalog profiling jobs FAILED (2026-10-08); 9 Data Profiling profiles of the same tables COMPLETED (2026-10-08)[^evidence]

[^evidence]: Field evidence
