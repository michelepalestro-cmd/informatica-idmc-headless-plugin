---
type: "IDMC Lesson"
title: "Enumerate the org's managed MCP registry before declaring an MCP wall"
description: "GET `https://hdm.<domain>.informaticacloud.com/a2e-mcp-asset-mgmt-svc/api/v1/mcp-servers?type=MANAGED` with IDS-SESSION-ID: `<v3_session>` lists every managed MCP server of the org with id, name, serverEndpointUrl and c…"
tags: ["claire-mcp", "overturned"]
x-idmc-id: "L-MCP-001"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Enumerate the org's managed MCP registry before declaring an MCP wall

GET `https://hdm.<domain>.informaticacloud.com/a2e-mcp-asset-mgmt-svc/api/v1/mcp-servers?type=MANAGED` with IDS-SESSION-ID: `<v3_session>` lists every managed MCP server of the org with id, name, serverEndpointUrl and context (for example jobmanagement, connectionmanagement, secureagentmanagement, diassetpromotion, cdgccatalogenrichment, cdgcsearchmetadata, cdgcdataqualityscore, dataqualityagent, dqverifyaddress, dataexplorationagent, datamanagementorchestrator, troubleshooting, logmanagement). One org exposed 19 servers with about 140 tools. A verdict based only on the MCP servers wired into the current session, or on GET /public/core/v3/mcpServers, is wrong: run tools/list against each server's serverEndpointUrl first-hand.

# Evidence

19 servers enumerated and tested with one read-only login (2026-09-23); registry reads in two orgs (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-069](../claire-mcp/L-MCP-069.md)
* [L-MCP-070](../claire-mcp/L-MCP-070.md)
* [L-MCP-071](../claire-mcp/L-MCP-071.md)
