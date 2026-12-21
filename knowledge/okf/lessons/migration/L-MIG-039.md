---
type: "IDMC Lesson"
title: "A TOOL_CONNECTION (MCP tool connection) does not import: recreate it in the designer"
description: "The migration service rejected an MCP tool connection with `MigrationSvc_031` 'Internal error' in three jobs, even after the package was fixed with the live URL and a bearer token (the export had carried `token:null`)."
tags: ["migration", "wall"]
x-idmc-id: "L-MIG-039"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A TOOL_CONNECTION (MCP tool connection) does not import: recreate it in the designer

The migration service rejected an MCP tool connection with `MigrationSvc_031` 'Internal error' in three jobs, even after the package was fixed with the live URL and a bearer token (the export had carried `token:null`). Recreate it in the Application Integration designer (MCP connection form) and attach it to its MCP server; the MCP_SERVER object itself imported.

# Evidence

three failed import jobs (2026-09-28)[^evidence]

[^evidence]: Field evidence
