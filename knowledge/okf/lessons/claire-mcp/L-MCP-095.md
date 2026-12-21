---
type: "IDMC Lesson"
title: "'What should we fix first?' is grounded when you add 'Use only the scores in the catalog'"
description: "Ask 'Which rule has the lowest score on the <warehouse> table <table>, and what should we fix first?"
tags: ["claire-mcp", "overturned"]
x-idmc-id: "L-MCP-095"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'What should we fix first?' is grounded when you add 'Use only the scores in the catalog'

Ask 'Which rule has the lowest score on the <warehouse> table <table>, and what should we fix first? Use only the scores in the catalog.' The answer ranks the failing rules with their data elements and a fix order, with no invented tail. 'What could be the reason for the low data quality score of the <warehouse> table <table>?' gives the same root causes by rule and field, run after run. Without the anchor the closing summary still adds generic issues that no rule measured. This overturns [L-MCP-088](../claire-mcp/L-MCP-088.md).

# Evidence

Fix-first with the anchor: no invented issues; score, low-score and fix-first prompts 5 of 5 in the UI and 3 of 3 over MCP, numbers matching a warehouse recomputation[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-088](../claire-mcp/L-MCP-088.md)
