---
type: "IDMC Lesson"
title: "Wire a local CLAIRE agent MCP server into Claude"
description: "The endpoint is a path on the CLAIRE API host: `<claire_api_url>/claire-orchestrator-ai-agent/api/v1/mcp`."
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-041"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Wire a local CLAIRE agent MCP server into Claude

The endpoint is a path on the CLAIRE API host: `<claire_api_url>/claire-orchestrator-ai-agent/api/v1/mcp`. The config keys claire_api_url, identity_url, username, password and client_id come from config or environment, never inline or in chat. Auth: POST `<identity_url>/api/v1/Login` for a sessionId, then GET `<identity_url>/api/v1/jwt/Token?client_id=<id>&nonce=<uuid>` with IDS-SESSION-ID for jwt_token (a fresh nonce per request; a 30-minute token that the shim refreshes itself). Register the shim with claude mcp add; the skill (how to call) and the MCP server (the callable) are two separate registrations.

# Evidence

Shim working in sessions; live schemas[^evidence]

[^evidence]: Field evidence
