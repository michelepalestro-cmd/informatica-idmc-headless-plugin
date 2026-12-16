---
type: "IDMC Lesson"
title: "Guards around a cycle: long-text capacity before, truncation suspects after"
description: "- **Before landing:** query the source for the longest value of each long-text column, and abort if any exceeds the landing capacity (32,000 characters for JSON-typed BigQuery columns)."
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-087"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Guards around a cycle: long-text capacity before, truncation suspects after

- **Before landing:** query the source for the longest value of each long-text column, and abort if any exceeds the landing capacity (32,000 characters for JSON-typed BigQuery columns). - **After the full cycle:** compute `max(length(col))` for STRING columns and `max(length(JSON_VALUE(col)))` for JSON columns of every IDMC-written table. Exactly 255 or exactly 32,000 means probable truncation, so fail the cycle. - **When the guard trips on a column that grew:** move it to the JSON landing path, make the next layer a view, and delete the redundant copy task.

# Evidence

the guard found a 354-character column, which moved to the JSON path; a forced full run verified 49 rows longer than 255 intact[^evidence]

[^evidence]: Field evidence
