---
type: "IDMC Lesson"
title: "When you present IDMC MCP coverage, mark each server as called-live or registry-only, and quote the tool count as a range"
description: "A capability slide built from the MCP registry listed all managed servers as if usable."
tags: ["claire-mcp", "process"]
x-idmc-id: "L-MCP-131"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-13"}]
stale_after: "2027-03-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# When you present IDMC MCP coverage, mark each server as called-live or registry-only, and quote the tool count as a range

A capability slide built from the MCP registry listed all managed servers as if usable. The KB evidence showed real calls for only some of them (connection management, Secure Agent management, the data-quality agent, address verification, the orchestrator and data-exploration agents); the rest were only enumerated (job, log, audit, asset promotion, catalog search, discovery and enrichment, provisioning, MDM search, user and IPU management, and a preview troubleshooting server). Per-server tool counts summed to about 120 while the enumeration summary said about 140, so say 'about 120-140 tools'. There is still no MCP verb for authoring mappings, deploying CDC or publishing CAI: those stay REST. The MCP layer itself is not metered, but the services behind each call bill as usual ([L-MCP-008](../claire-mcp/L-MCP-008.md), [L-MCP-026](../claire-mcp/L-MCP-026.md)). Refines [L-MCP-119](../claire-mcp/L-MCP-119.md).

# Evidence

20 servers in the registry; 7 with recorded live calls; 13 listed only; tool sum about 120 vs summary 140 (2026-11-13)[^evidence]

[^evidence]: Field evidence
