---
type: "IDMC Lesson"
title: "The AI Agent Engineering 'New...' dialog shows exactly which agent asset types the org is entitled to"
description: "Open AI Agent Engineering and click 'New...'."
tags: ["claire-mcp", "wall", "503"]
x-idmc-id: "L-MCP-080"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The AI Agent Engineering 'New...' dialog shows exactly which agent asset types the org is entitled to

Open AI Agent Engineering and click 'New...'. An org entitled to agents lists agent, tool and MCP tool asset types; an org that lists only 'Composite MCP Server' cannot create a tool connection (TOOL_CONNECTION) or an agent, and importing a TOOL_CONNECTION from another org fails with 'Internal error'. Corroborate on the agent: no `AIAgentRuntime` engine, and 'AI Agent Engineering' absent from the runtime-environment selection list. In that org the `a2e-flow-mgmt-svc` answered an empty 503 on every path, a bogus twin included, so its REST probes prove nothing. The managed MCP registry and OAuth clients (`a2e-mcp-asset-mgmt-svc`) still work there. It is not a UI step and not a simple licence toggle: the vendor is sunsetting the AI Agent Engineering builder (vendor KB, May 2026), and external MCP tool connections remain only in private-preview orgs. Plan around it: point external agents at a self-hosted MCP gateway that fronts the managed servers.

# Evidence

Playwright read of the dialog; engine and selection diff against an entitled org; 503 on real and bogus paths (2026-09-30)[^evidence]

[^evidence]: Field evidence
