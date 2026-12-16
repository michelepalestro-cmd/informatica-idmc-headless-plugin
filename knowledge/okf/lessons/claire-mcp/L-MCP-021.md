---
type: "IDMC Lesson"
title: "An MCP OAuth client stores its creator's password: recreate it when that password rotates"
description: "The client is created with the user's username and password in its credentials, so a password change breaks it."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-021"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An MCP OAuth client stores its creator's password: recreate it when that password rotates

The client is created with the user's username and password in its credentials, so a password change breaks it. Recreate the client and copy the new secret to every consumer (gateways, cron jobs, scripts), and keep the consumer list next to the client name.

# Evidence

Cutover rotation checklist[^evidence]

[^evidence]: Field evidence
