---
type: "IDMC Lesson"
title: "A self-hosted MCP server over governed data: read-only tools and a hard denylist"
description: "Expose read-only tools over published rows only, enforce a hard field denylist (encrypted fields, API keys, e-mail, phone) inside the server, expose no write tools, read live first with a snapshot fallback, and stamp ev…"
tags: ["claire-mcp", "security"]
x-idmc-id: "L-MCP-015"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A self-hosted MCP server over governed data: read-only tools and a hard denylist

Expose read-only tools over published rows only, enforce a hard field denylist (encrypted fields, API keys, e-mail, phone) inside the server, expose no write tools, read live first with a snapshot fallback, and stamp every answer with its source. Tools that shell out to a CLI break on hosts where that CLI is not installed.

# Evidence

An early build failed on sensitive columns and on a missing CLI; fixed with a server-side denylist and a snapshot fallback[^evidence]

[^evidence]: Field evidence
