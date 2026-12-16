---
type: "IDMC Lesson"
title: "Classify each flow before sizing IPUs, and ask for counts and sizes, not runtimes"
description: "A live database source with ongoing changes = CDI plus CDC (one Database Ingestion and Replication task does the initial snapshot and the change capture)."
tags: ["ipu-licensing", "recipe"]
x-idmc-id: "L-IPU-008"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-21"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-21"}]
stale_after: "2027-01-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Classify each flow before sizing IPUs, and ask for counts and sizes, not runtimes

A live database source with ongoing changes = CDI plus CDC (one Database Ingestion and Replication task does the initial snapshot and the change capture). One-time batch reads, file drops, ETL and DQ = CDI (DQ bills as DQ hours inside a CDI mapping). Application writes and API ingests = CAI API calls. A BI tool live-querying the warehouse = no IPU. Ask for records per month and row size, files per month and file size, calls per month and complexity, never for runtimes. Work volumes down from business drivers (sites x active customers x activity per customer x cadence), not from discovery sample files: in one engagement the sample-derived anchor was about 3x too low and published industry benchmarks matched the driver-derived figure. Give the customer three plain input columns that mirror the calculator's own questions ('What the calculator asks for', 'How much per month', 'How big / how complex') plus a computed output column they never fill in; for compute-hour lines ask for the calculator's complexity level (Simple, Moderate, Complex), never a runtime; define a record as one row and its size as the KB it takes, not a column count. Report steady state (about 36 IPU a month in that case) and a peak band that combines growth, a faster cadence and batched versus unbatched API writes (about 100 to about 147, [L-IPU-009](../ipu-licensing/L-IPU-009.md)), and check feasibility against the target API's own concurrency limits.

# Evidence

Sizing worksheet method (2026-09-21); one sizing engagement recomputed with the calculator's engine and checked against industry benchmarks (2026-09-21)[^evidence]

[^evidence]: Field evidence
