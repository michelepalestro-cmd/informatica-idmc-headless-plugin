---
type: "IDMC Lesson"
title: "A local MCP gateway holds the OAuth client and proxies the managed servers"
description: "Run one small gateway container that holds the org's OAuth client credentials (a 0600 env file), refreshes the token and exposes the managed servers' tools through one local streamable-HTTP endpoint with server-prefixed…"
tags: ["claire-mcp", "process"]
x-idmc-id: "L-MCP-031"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A local MCP gateway holds the OAuth client and proxies the managed servers

Run one small gateway container that holds the org's OAuth client credentials (a 0600 env file), refreshes the token and exposes the managed servers' tools through one local streamable-HTTP endpoint with server-prefixed names (for example address_verify_address). Scripts and cron jobs then need no IDMC credentials. Moving to another org means recreating the client there, swapping the env file and the MCP base URL, rebuilding with a new image tag, and keeping the previous tag for rollback.

# Evidence

An org switch through the gateway: 83 Informatica tools; verify_address answered Status Ok[^evidence]

[^evidence]: Field evidence
