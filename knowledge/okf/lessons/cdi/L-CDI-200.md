---
type: "IDMC Lesson"
title: "Generated mappings must carry the BigQuery writer poll interval (default 10 s)"
description: "The BigQuery V2 writer polls its load job every 10 s by default, adding up to ~9 s per BigQuery target."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-200"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Generated mappings must carry the BigQuery writer poll interval (default 10 s)

The BigQuery V2 writer polls its load job every 10 s by default, adding up to ~9 s per BigQuery target. A mapping that writes 10 BigQuery tables pays it 10 times. Set `jobPollInterval`/`pollInterval` = 1 and the advanced attribute 'Job Poll Interval In Seconds' = 1 on every BigQuery target, and put them in the generator's template so new mappings inherit them. Measured on the same mapping and rows: 127 s → 56 s. A consolidation that forgot them made its lane slower than the tasks it replaced.

# Evidence

Same scratch mapping 127 s vs 56 s; an earlier task-level change 114 s → 40-69 s (2026-09-29/30)[^evidence]

[^evidence]: Field evidence
