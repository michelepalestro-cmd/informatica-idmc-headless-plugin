---
type: "IDMC Lesson"
title: "MCP OAuth clients can only be created in the UI wizard"
description: "Only the Configuration > MCP Server Authorization wizard was documented, and a migration runbook draft repeated it."
tags: ["claire-mcp", "process"]
x-idmc-id: "L-MCP-072"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
status: "deprecated"
superseded_by: "/lessons/claire-mcp/L-MCP-018.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MCP OAuth clients can only be created in the UI wizard

Only the Configuration > MCP Server Authorization wizard was documented, and a migration runbook draft repeated it. POST .../a2e-mcp-asset-mgmt-svc/api/v1/oauth2clients created a client with 201 on 2026-09-28; the secret is still shown only once. Was believed 2026-07-26 to 2026-09-28; overturned by [L-MCP-018](../claire-mcp/L-MCP-018.md).

# Evidence

Vendor guide pp.17-18; draft runbook[^evidence]

[^evidence]: Field evidence
