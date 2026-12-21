---
type: "IDMC Lesson"
title: "The CLAIRE agent MCP server is read-only: it cannot provision agents, connections or assets"
description: "The CLAIRE orchestrator MCP server can read org metadata but could not register agents, create connections or author assets."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-010"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-18"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The CLAIRE agent MCP server is read-only: it cannot provision agents, connections or assets

The CLAIRE orchestrator MCP server can read org metadata but could not register agents, create connections or author assets. Do not plan provisioning through it; use REST or the managed operations servers (connectionmanagement, secureagentmanagement, diassetpromotion) instead.

# Evidence

Read-only responses only[^evidence]

[^evidence]: Field evidence
