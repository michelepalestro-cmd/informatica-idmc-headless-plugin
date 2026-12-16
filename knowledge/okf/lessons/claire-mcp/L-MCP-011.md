---
type: "IDMC Lesson"
title: "AI Agent Engineering MCP capacity can be present even when the v3 object census shows zero"
description: "A count of 0 for AI_AGENT, GENAI_AGENT and MCP_SERVER in GET /public/core/v3/objects?q=type==..."
tags: ["claire-mcp", "overturned"]
x-idmc-id: "L-MCP-011"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# AI Agent Engineering MCP capacity can be present even when the v3 object census shows zero

A count of 0 for AI_AGENT, GENAI_AGENT and MCP_SERVER in GET /public/core/v3/objects?q=type==... was read as 'AI Agent Engineering is not entitled', but the type filter is not validated (fake types also return 0) and an org registry later listed 19 managed servers. Re-check per org through the hdm registry and the AI Agent Engineering pages before building workarounds.

# Evidence

A registry of 19 servers; hedge: not directly re-probed on the org where the census was 0[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-075](../claire-mcp/L-MCP-075.md)
