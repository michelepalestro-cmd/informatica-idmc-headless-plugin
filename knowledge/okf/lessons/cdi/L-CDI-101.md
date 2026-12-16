---
type: "IDMC Lesson"
title: "Recover lost transform SQL from the warehouse job history"
description: "If the SQL that built some marts is lost, search the warehouse's query/job history (e.g."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-101"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Recover lost transform SQL from the warehouse job history

If the SQL that built some marts is lost, search the warehouse's query/job history (e.g. BigQuery `INFORMATION_SCHEMA` jobs) for jobs whose destination table matches each mart. Recover the statement and validate it against the current table. That becomes the spec for new tasks or mappings.

# Evidence

14 build statements recovered read-only; 12/14 exact parity (2 were stale one-off snapshots)[^evidence]

[^evidence]: Field evidence
