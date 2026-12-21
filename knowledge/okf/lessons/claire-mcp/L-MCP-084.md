---
type: "IDMC Lesson"
title: "An upstream HTTP 500 hangs a proxied MCP call forever: set the client timeout"
description: "When an upstream MCP server answers a request with HTTP 500 (MCP Toolbox does this for a failing SQL tool, with a JSON-RPC error body), the streamable-HTTP client raises inside a background task nobody awaits (`Task exc…"
tags: ["claire-mcp", "gotcha", "HTTP 500"]
x-idmc-id: "L-MCP-084"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An upstream HTTP 500 hangs a proxied MCP call forever: set the client timeout

When an upstream MCP server answers a request with HTTP 500 (MCP Toolbox does this for a failing SQL tool, with a JSON-RPC error body), the streamable-HTTP client raises inside a background task nobody awaits (`Task exception was never retrieved … HTTPStatusError`), and the proxied call never completes. Give every proxy client a `timeout` (for example 60 s for a SQL toolbox, 300 s for long vendor skills) so the agent gets an error it can act on.

# Evidence

hang reproduced with a failing SQL tool; 'Task exception was never retrieved … HTTPStatusError' in the gateway log; with a timeout the error reaches the caller (2026-09-30)[^evidence]

[^evidence]: Field evidence
