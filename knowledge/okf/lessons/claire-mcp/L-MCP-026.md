---
type: "IDMC Lesson"
title: "MCP looks free during preview, but the backing services bill IPUs"
description: "MCP usage is not separately metered during the AI Agent Engineering preview, but every backing CDGC, CDI, Marketplace or MDM call bills IPUs at the normal service rate card."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-026"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MCP looks free during preview, but the backing services bill IPUs

MCP usage is not separately metered during the AI Agent Engineering preview, but every backing CDGC, CDI, Marketplace or MDM call bills IPUs at the normal service rate card. An agent looping on an orchestration prompt can generate real consumption while the MCP line reads zero: budget the underlying service, not the MCP layer.

# Evidence

Vendor guide p.7[^evidence]

[^evidence]: Field evidence
