---
type: "IDMC Lesson"
title: "GET /public/core/v3/mcpServers is the org's MCP registry"
description: "A populated answer on one org (2 servers) and a 404 on another were read as 'no vendor MCP server is reachable'."
tags: ["claire-mcp", "route", "404"]
x-idmc-id: "L-MCP-070"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
status: "deprecated"
superseded_by: "/lessons/claire-mcp/L-MCP-001.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# GET /public/core/v3/mcpServers is the org's MCP registry

A populated answer on one org (2 servers) and a 404 on another were read as 'no vendor MCP server is reachable'. The registry is on `hdm.<domain>/a2e-mcp-asset-mgmt-svc/api/v1/mcp-servers`, and the v3 404 was probably a wrong-path or wrong-host result. Was believed 2026-07-25; overturned by [L-MCP-001](../claire-mcp/L-MCP-001.md).

# Evidence

200 with 2 servers on one org; 404 on another[^evidence]

[^evidence]: Field evidence
