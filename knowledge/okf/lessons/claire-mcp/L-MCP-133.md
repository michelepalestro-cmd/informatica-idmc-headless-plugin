---
type: "IDMC Lesson"
title: "October 2026 MCP platform changes: protocol 2026-07-28, renamed OAuth servers, scopes, resources, tool states and monitoring"
description: "The managed servers now speak the stateless MCP protocol 2026-07-28 over streamable HTTP in dual-era mode, so 2025-06-18 clients keep working, and MCP Python SDK v2 is supported."
tags: ["claire-mcp", "fact"]
x-idmc-id: "L-MCP-133"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# October 2026 MCP platform changes: protocol 2026-07-28, renamed OAuth servers, scopes, resources, tool states and monitoring

The managed servers now speak the stateless MCP protocol 2026-07-28 over streamable HTTP in dual-era mode, so 2025-06-18 clients keep working, and MCP Python SDK v2 is supported. The OAuth 2.1 server is renamed 'Informatica OAuth Server (Authorization Code Grant)' and the OAuth 2.0 one 'Informatica OAuth Server (Client Credentials Grant)'; their clients are 'Authorization Code' and 'Client Credentials' clients. Authorization Code clients get the scopes `mcp:tools:read`, `mcp:tools:write` and `mcp:tools:execute` (resources need `mcp:resources:read`); clients created before the release inherit all three tool scopes. Servers can publish read-only resources (API, File or Zip, such as skill files) on a Resources tab, tools carry Preview, Active or Deprecated states, the Actions tab is now Tools, and a Monitor page shows invocations, error rate, average, P95 and P99 duration and connected clients for 90 days with CSV export (privilege 'View MCP Monitoring'). The shared servers are also offered on Databricks Marketplace and MuleSoft Anypoint Exchange, not all on each. No official page read that day confirmed A2A support or GA of external MCP tool connections, and the metering page answered 404.

# Evidence

Vendor MCP What's New, Changed behavior and changelog pages for October 2026 (published 2026-11-10), read 2026-11-19; not exercised[^evidence]

[^evidence]: Field evidence
