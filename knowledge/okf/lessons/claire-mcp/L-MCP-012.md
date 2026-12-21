---
type: "IDMC Lesson"
title: "AI Agent Engineering 'Fetch Actions' for an MCP tool can fail with 401 from IDMC itself"
description: "In AI Agent Engineering, New Tool > MCP Tool > Token Authentication (prefix 'Authorization:Bearer ') > Fetch Actions made POST a2e-flow-mgmt-svc/api/v1/mcp/fetch-actions return 401 from IDMC; the request never reached t…"
tags: ["claire-mcp", "wall", "401"]
x-idmc-id: "L-MCP-012"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# AI Agent Engineering 'Fetch Actions' for an MCP tool can fail with 401 from IDMC itself

In AI Agent Engineering, New Tool > MCP Tool > Token Authentication (prefix 'Authorization:Bearer ') > Fetch Actions made POST a2e-flow-mgmt-svc/api/v1/mcp/fetch-actions return 401 from IDMC; the request never reached the MCP server (its access log stayed empty) and Save was a no-op, although the user held Admin plus Designer. That is most likely an entitlement or licence limit of that org. In a new org, test a trivial MCP tool connection before building an agent (a reusable template is the Agent Hub 'Business Insights AI Agent using CDGC Metadata Discovery'; swap its execute tools for MCP tools).

# Evidence

401 with an empty server access log[^evidence]

[^evidence]: Field evidence
