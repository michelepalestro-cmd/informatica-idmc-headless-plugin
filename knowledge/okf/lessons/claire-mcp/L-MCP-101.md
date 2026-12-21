---
type: "IDMC Lesson"
title: "The written insights describe only the first ~5 rows; trust the chart or table, and name the filter columns"
description: "For long results (a daily trend, week-over-week per group, per-customer daily counts) the 'Analysis & Insights' text is written from the first ~5 rows while the chart or table holds the full result: one narrative covere…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-101"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The written insights describe only the first ~5 rows; trust the chart or table, and name the filter columns

For long results (a daily trend, week-over-week per group, per-customer daily counts) the 'Analysis & Insights' text is written from the first ~5 rows while the chart or table holds the full result: one narrative covered only the first five days of a month, another claimed a constant value its own chart contradicted, and a projection computed in the table was never stated. Show the card, not the narrative. CLAIRE also does exactly what the SQL says: a pseudo-category value (a placeholder 'subscription' value in a store column) won 'most revenue', and blank keys topped 'most orders'. Name the filter and definition columns in the prompt (a test flag, the activity date, the kind column) and exclude placeholder values explicitly.

# Evidence

Multi-row answers compared with their own charts and with warehouse results[^evidence]

[^evidence]: Field evidence
