---
type: "IDMC Lesson"
title: "truncateTarget=true was ignored on some BigQuery targets; use the write disposition"
description: "With BigQuery V2 as the target, `truncateTarget=true` on the task was ignored for some mappings and rows doubled on every run."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-155"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# truncateTarget=true was ignored on some BigQuery targets; use the write disposition

With BigQuery V2 as the target, `truncateTarget=true` on the task was ignored for some mappings and rows doubled on every run. Set `writeDisposition` "Write truncate" in `oprRuntimeAttrs`, or truncate each target yourself right before its run. If rows double on an Insert-mode mapping, also check the mapping model's `TruncateTable` property: with NO it appends.

# Evidence

gold tables doubled on every run (19 → 38 → 57) while other tasks with the same flag truncated[^evidence]

[^evidence]: Field evidence
