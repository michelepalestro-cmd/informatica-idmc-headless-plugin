---
type: "IDMC Lesson"
title: "CLAIRE agent servers say SUCCESS without answering: read the ARTIFACT text"
description: "With name and external_id taken from catalog discovery, datamanagementorchestrator.orchestrate answered 'I didn't find any relevant information for your query' about a table that cdgccatalogdiscovery.search_assets had j…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-155"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-20"}]
stale_after: "2027-03-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE agent servers say SUCCESS without answering: read the ARTIFACT text

With name and external_id taken from catalog discovery, datamanagementorchestrator.orchestrate answered 'I didn't find any relevant information for your query' about a table that cdgccatalogdiscovery.search_assets had just found by keyword (twice); dataexplorationagent.data_explore on a JDBC (ClickHouse) catalog table returned only END_OF_ANSWER after 'Connecting to Secure Agent...'; dataqualityagent.data_profiling on a catalog table returned 'An error occurred while processing data profile request'. All three ended with status SUCCESS after 13-36 s. Treat SUCCESS as 'finished', read the ARTIFACT BlockText, and resolve the asset with search_assets or get_asset_details first; data_explore needs a supported warehouse ([L-MCP-114](../claire-mcp/L-MCP-114.md)) and the DQ agent works on uploaded files ([L-MCP-112](../claire-mcp/L-MCP-112.md)).

# Evidence

Proven 2026-11-20: three agent runs polled to has_more=false; orchestrate repeated with the same result[^evidence]

[^evidence]: Field evidence
