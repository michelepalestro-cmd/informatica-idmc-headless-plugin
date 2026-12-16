---
type: "IDMC Lesson"
title: "Create-new-at-runtime targets in Insert mode append duplicates on re-runs"
description: "A mapping whose target is created at run time, in Insert mode, creates the table on the first run and appends the full row set on every later run."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-166"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-19"}]
stale_after: "2026-12-17"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create-new-at-runtime targets in Insert mode append duplicates on re-runs

A mapping whose target is created at run time, in Insert mode, creates the table on the first run and appends the full row set on every later run. Truncate first, or use an upsert. If a table with an older schema already exists, the run does not rebuild it and hits column mismatches: drop it first. In cloned template packages the mapping's target session property `TruncateTable` (some entries spell it `Truncate Table`) can be NO, which makes every run append its full row set (a re-fired task doubled its target from 10 to 20 rows): patch both spellings to YES in the mapping model and recompute the package checksums before importing; the engine then truncates before load with no external pre-step ([L-CDI-155](../cdi/L-CDI-155.md)).

# Evidence

source 52 = target 52 after one run; duplicates on re-runs; write failures cleared after dropping the old tables; re-runs doubled a target 10 -> 20 before the TruncateTable patch, and it stayed at 10 across repeated re-fires and 18 scheduler-fired runs after it (2026-07-09)[^evidence]

[^evidence]: Field evidence
