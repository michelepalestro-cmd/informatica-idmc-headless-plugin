---
type: "IDMC Lesson"
title: "'Show me the SQL' and 'generate SQL' are refused: use Show Code"
description: "Asking for the SQL in chat ('show me the SQL', 'Generate SQL ...') returns 'I cannot show or generate code, scripts, or SQL directly due to platform constraints'."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-102"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Show me the SQL' and 'generate SQL' are refused: use Show Code

Asking for the SQL in chat ('show me the SQL', 'Generate SQL ...') returns 'I cannot show or generate code, scripts, or SQL directly due to platform constraints'. Ask the question with 'Query the data.' instead, then open the Show Code expander under the result: it holds the full warehouse SQL that ran. Ask for the chart type (bar, pie, line) in the same prompt; the card toggles table, bar, pie and line and offers download and copy.

# Evidence

Two refusals in chat; Show Code present under every data answer[^evidence]

[^evidence]: Field evidence
