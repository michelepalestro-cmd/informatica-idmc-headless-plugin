---
type: "IDMC Lesson"
title: "The MCP OAuth client lifecycle in the UI"
description: "Configuration > MCP Server Authorization > Add OAuth Client: Authentication (IDMC username and password), Details (name, description, token timeout), Resources (which MCP servers), then Generate Credentials, which shows…"
tags: ["claire-mcp", "process"]
x-idmc-id: "L-MCP-022"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The MCP OAuth client lifecycle in the UI

Configuration > MCP Server Authorization > Add OAuth Client: Authentication (IDMC username and password), Details (name, description, token timeout), Resources (which MCP servers), then Generate Credentials, which shows the client ID, the secret and the auth header value (base64 of id:secret) once. Regenerate Secret re-authenticates first; Disable stops token issuance without deleting (the right response to a compromise); Edit changes the name, description, timeout or server scope; Download CSV lists every client with status, servers and last update, ignoring on-screen filters.

# Evidence

Vendor guide (April 2026) pp.17-18[^evidence]

[^evidence]: Field evidence
