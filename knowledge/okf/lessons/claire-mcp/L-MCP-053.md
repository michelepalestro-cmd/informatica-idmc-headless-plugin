---
type: "IDMC Lesson"
title: "CLAIRE GPT NL-to-SQL and Show Code are UI-only and slow"
description: "The managed agent MCP routes (`orchestrate`, `data_explore`) answer the same questions headless; Show Code itself is still a UI element."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-053"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
status: "deprecated"
superseded_by: "/lessons/claire-mcp/L-MCP-111.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT NL-to-SQL and Show Code are UI-only and slow

The managed agent MCP routes (`orchestrate`, `data_explore`) answer the same questions headless; Show Code itself is still a UI element. Original text: NL-to-SQL questions show 'Generating queries...' and can take from many seconds to minutes; the generated SQL appears under Show Code in the UI after the query completes. There is no headless invocation route. Was believed 2026-07-09 to 2026-09-30; overturned by [L-MCP-111](../claire-mcp/L-MCP-111.md).

# Evidence

Live UI query engaged with a 'Generating queries...' status; overturned by L-MCP-111 (2026-10-01)[^evidence]

[^evidence]: Field evidence
