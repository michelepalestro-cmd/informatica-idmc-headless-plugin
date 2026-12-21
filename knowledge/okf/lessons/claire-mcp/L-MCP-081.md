---
type: "IDMC Lesson"
title: "External MCP tool connections are retired with the AI Agent Engineering builder: newer orgs cannot create them"
description: "A vendor support notice (May 2026) sunsets the standalone AI Agent Engineering builder in favour of 'headless' data management: the vendor-hosted MCP servers (data integration, data quality, MDM, catalog) stay generally…"
tags: ["claire-mcp", "overturned", "404"]
x-idmc-id: "L-MCP-081"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# External MCP tool connections are retired with the AI Agent Engineering builder: newer orgs cannot create them

A vendor support notice (May 2026) sunsets the standalone AI Agent Engineering builder in favour of 'headless' data management: the vendor-hosted MCP servers (data integration, data quality, MDM, catalog) stay generally available, and the CLAIRE agents are being turned into skills callable over MCP, A2A or an agent SDK (preview announced). External MCP servers as agent tools (`TOOL_CONNECTION` / `MCPConnectionAsset`) survive only in orgs that were in the private preview. On a newer org, AI Agent Engineering → MCP Servers → New offers only 'Composite MCP Server' (CAI processes exposed as tools); the CAI connection types have no MCP entry; `a2e-mcp-asset-mgmt-svc` answers `/tool-connections`, `/connections`, `/mcp-connections` and `/tools` with the same 404 as a bogus twin; and importing the asset fails ([L-CAI-027](../cai/L-CAI-027.md)), so 'recreate it in the designer' works only on a preview org. It is not an entitlement to request. Invert the design: your own agent (any MCP client) calls the vendor-hosted MCP servers plus your own MCP server, for example through one aggregating gateway ([L-MCP-082](../claire-mcp/L-MCP-082.md)).

# Evidence

vendor support notice (May 2026) plus confirmation from a vendor contact (2026-09-29); UI and REST sweep on a newer org: only 'Composite MCP Server' offered, bogus-twin 404s, import failure (2026-09-29)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-013](../claire-mcp/L-MCP-013.md)
