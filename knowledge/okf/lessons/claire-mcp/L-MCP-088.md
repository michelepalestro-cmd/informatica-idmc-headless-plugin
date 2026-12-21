---
type: "IDMC Lesson"
title: "'What should we fix first?' mixes real scores with invented issues; ask for the score and its rules instead"
description: "The anchor 'Use only the scores in the catalog' removed the invented tail on 2026-10-01."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-088"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
status: "deprecated"
superseded_by: "/lessons/claire-mcp/L-MCP-095.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'What should we fix first?' mixes real scores with invented issues; ask for the score and its rules instead

The anchor 'Use only the scores in the catalog' removed the invented tail on 2026-10-01. Original text: With no data quality scores on the asset, the answer invents plausible issues (nulls in an id, bad formats in a column that does not exist, out-of-range ages). With real scores its first part ranks the failing rules correctly, but the closing summary still adds generic issues (duplicates, referential integrity) that no rule measured. 'What is the data quality score of the `<warehouse>` table `<table>`, and which rules are applied to it?' returns the overall and per-dimension scores, the lowest rules with their data elements and a fix order, and it matched the warehouse recomputation. Was believed 2026-09-30; overturned by [L-MCP-095](../claire-mcp/L-MCP-095.md).

# Evidence

Runs before and after the asset had scores, compared with the same checks recomputed in the warehouse (2026-09-30); overturned by L-MCP-095 (2026-10-01)[^evidence]

[^evidence]: Field evidence
