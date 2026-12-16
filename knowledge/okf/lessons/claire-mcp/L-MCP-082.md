---
type: "IDMC Lesson"
title: "One MCP endpoint for outside agents: aggregate your database tools and the vendor-hosted MCP servers in a FastMCP gateway"
description: "Mount one FastMCP proxy per upstream: your MCP Toolbox server unprefixed, and each vendor-hosted server (`https://mcp.<domain>.informaticacloud.com/mcp-servers/public/<server>`) under a short prefix, authenticated with…"
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-082"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One MCP endpoint for outside agents: aggregate your database tools and the vendor-hosted MCP servers in a FastMCP gateway

Mount one FastMCP proxy per upstream: your MCP Toolbox server unprefixed, and each vendor-hosted server (`https://mcp.<domain>.informaticacloud.com/mcp-servers/public/<server>`) under a short prefix, authenticated with a client-credentials token from the org's MCP OAuth client ([L-MCP-018](../claire-mcp/L-MCP-018.md)), refreshed before expiry and on a 401. Give the vendor servers a plain `Client`: they reject the sampling capability that `ProxyClient` advertises. Guard write and admin tools per server with a middleware that hides and refuses them by name (connection create/update/delete, agent service start/stop, job stop/terminate). Put TLS and authentication in front of it, cache each upstream's tool inventory ([L-MCP-083](../claire-mcp/L-MCP-083.md)) and set client timeouts ([L-MCP-084](../claire-mcp/L-MCP-084.md)); any MCP client then sees one combined tool list (86-89 tools here).

# Evidence

initialize + tools/list from outside the host, SQL and vendor tool calls answered, guarded tools refused (2026-09-30)[^evidence]

[^evidence]: Field evidence
