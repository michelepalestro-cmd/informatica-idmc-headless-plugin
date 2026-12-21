---
type: "IDMC Lesson"
title: "Session auth reaches every managed server: plain tools/call for standard servers, nested envelope only for CLAIRE agents"
description: "A user session works for all 25 managed servers without an OAuth client: Bearer = identity-service JWT (client_id idmc_api) minted from the v3 session, plus IDS-SESSION-ID."
tags: ["claire-mcp", "route"]
x-idmc-id: "L-MCP-152"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-20"}]
stale_after: "2027-03-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Session auth reaches every managed server: plain tools/call for standard servers, nested envelope only for CLAIRE agents

A user session works for all 25 managed servers without an OAuth client: Bearer = identity-service JWT (client_id idmc_api) minted from the v3 session, plus IDS-SESSION-ID. Standard servers take a plain tools/call; wrapping their arguments in a JSON-RPC envelope returns -32602 'doesn't accept arguments, but it received [id, jsonrpc, method, params]'. Only the CLAIRE agent servers (datamanagementorchestrator, dataexplorationagent, dataqualityagent) need the nested envelope: their inputSchema itself requires id, jsonrpc, method and params. Use this for testing and ad-hoc reads; keep OAuth clients for daemons ([L-MCP-031](../claire-mcp/L-MCP-031.md)). Refines [L-MCP-028](../claire-mcp/L-MCP-028.md).

# Evidence

Proven 2026-11-20: about 170 tools/call in two orgs with session auth; the nested form rejected on connectionmanagement[^evidence]

[^evidence]: Field evidence
