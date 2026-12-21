---
type: "IDMC Lesson"
title: "Advertised tools with no backend: get_asset_history and get_asset_lineage answer 'Unknown tool'"
description: "tools/list advertises cdgccatalogassethistory.get_asset_history and cdgccatalogdiscovery.get_asset_lineage, but a valid call returns 'The tool's backend request failed: 400 Bad Request: {\"error\":\"Unknown tool: <name>\"}'…"
tags: ["claire-mcp", "gotcha", "400"]
x-idmc-id: "L-MCP-153"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-20"}]
stale_after: "2027-03-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Advertised tools with no backend: get_asset_history and get_asset_lineage answer 'Unknown tool'

tools/list advertises cdgccatalogassethistory.get_asset_history and cdgccatalogdiscovery.get_asset_lineage, but a valid call returns 'The tool's backend request failed: 400 Bad Request: {"error":"Unknown tool: <name>"}' in both orgs tested. Schema validation runs first (a wrong direction value is rejected with -32602; the right one, upstream, downstream or both, reaches the dead backend). For lineage use cdgcsearchmetadata.get_asset_details or the REST asset read's lineage segment ([L-CDGC-181](../cdgc/L-CDGC-181.md)); for asset history there is no working MCP route. A tool in tools/list is not proof that it works: make one call ([L-MCP-131](../claire-mcp/L-MCP-131.md)). Confirms [L-MCP-148](../claire-mcp/L-MCP-148.md).

# Evidence

Proven 2026-11-20: HTTP 200 with backend 400 'Unknown tool' on both tools, three calls in two orgs[^evidence]

[^evidence]: Field evidence
