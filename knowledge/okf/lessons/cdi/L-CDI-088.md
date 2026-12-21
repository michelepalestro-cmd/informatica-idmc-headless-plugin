---
type: "IDMC Lesson"
title: "Truncate the targets of 0-row successes yourself, stage by stage"
description: "With the BigQuery V2 target in Bulk mode and \"Write truncate\", a task whose source returns 0 rows does not touch the target, so a table that drops from N rows to 0 keeps its stale rows."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-088"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Truncate the targets of 0-row successes yourself, stage by stage

With the BigQuery V2 target in Bulk mode and "Write truncate", a task whose source returns 0 rows does not touch the target, so a table that drops from N rows to 0 keeps its stale rows. After each stage, run `TRUNCATE TABLE` on the target of every task that SUCCEEDED writing 0 rows. Go stage by stage (landing, then raw) so an emptied upstream cascades.

# Evidence

a table whose source dropped to 0 rows kept its stale rows; the guard's log showed the zero-row truncates[^evidence]

[^evidence]: Field evidence
