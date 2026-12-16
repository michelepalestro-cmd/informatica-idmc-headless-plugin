---
type: "IDMC Lesson"
title: "MCP tool connections do not survive a migration import"
description: "An Application Integration TOOL_CONNECTION (a connection to an external MCP server) failed to import with `MigrationSvc_031` \"Internal error\" in three jobs, even after the package was fixed with the live URL and bearer…"
tags: ["cai", "wall"]
x-idmc-id: "L-CAI-027"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MCP tool connections do not survive a migration import

An Application Integration TOOL_CONNECTION (a connection to an external MCP server) failed to import with `MigrationSvc_031` "Internal error" in three jobs, even after the package was fixed with the live URL and bearer token. Recreate it in the Application Integration designer (MCP connection form) and attach it to its MCP server object; the MCP_SERVER object itself imported.

# Evidence

three failed import jobs (2026-09-28)[^evidence]

[^evidence]: Field evidence
