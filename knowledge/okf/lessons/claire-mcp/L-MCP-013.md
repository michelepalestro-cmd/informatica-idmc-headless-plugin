---
type: "IDMC Lesson"
title: "MCP tool connections do not migrate: recreate them in the Application Integration designer"
description: "Recreating works only on an org that was in the AI Agent Engineering private preview; newer orgs do not offer the connection type at all."
tags: ["claire-mcp", "wall"]
x-idmc-id: "L-MCP-013"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
status: "deprecated"
superseded_by: "/lessons/claire-mcp/L-MCP-081.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MCP tool connections do not migrate: recreate them in the Application Integration designer

Recreating works only on an org that was in the AI Agent Engineering private preview; newer orgs do not offer the connection type at all. Original text: Importing a TOOL_CONNECTION (an Application Integration connection to an external MCP server) failed with MigrationSvc_031 'Internal error' in several jobs, even with the live URL and bearer token supplied; it is not offered under Data Integration New Asset. Recreate it in the Application Integration designer (MCP connection form), re-enter the token and attach it to the MCP server object. A migration scope selected by tag also misses untagged MCP_SERVER and TOOL_CONNECTION objects, so cross-check the project folder and export the stragglers separately. Was believed 2026-09-28 to 2026-09-29; overturned by [L-MCP-081](../claire-mcp/L-MCP-081.md).

# Evidence

Three failed import jobs; package cross-check by a second session[^evidence]

[^evidence]: Field evidence
