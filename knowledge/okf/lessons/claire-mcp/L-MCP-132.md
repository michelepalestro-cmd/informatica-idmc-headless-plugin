---
type: "IDMC Lesson"
title: "Read the vendor's MCP catalog from the public registry, no login: 23 servers as of the October 2026 release"
description: "`GET https://hdm.<domain>.informaticacloud.com/mcp-registry/v0.1/servers?limit=100` needs no IDMC login and follows the official MCP registry standard."
tags: ["claire-mcp", "route"]
x-idmc-id: "L-MCP-132"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read the vendor's MCP catalog from the public registry, no login: 23 servers as of the October 2026 release

`GET https://hdm.<domain>.informaticacloud.com/mcp-registry/v0.1/servers?limit=100` needs no IDMC login and follows the official MCP registry standard. It lists every shared server as `com.informatica.idmc/<context>` with a title, a version and one streamable-http remote at `https://mcp.<domain>.informaticacloud.com/mcp-servers/public/<context>` that takes `IDS-SESSION-ID` or `Authorization: Bearer <token>`. It answered 23 servers: the 19 of the September org registry plus `ordermanagement` (Data Marketplace Order Management, September: create, get, list, approve, reject, fulfill, cancel and delete orders), `cdgccatalogassethistory` (get_asset_history), `policymanagement` (Data Access Management: 32 tools for access policies, row filters, de-identification and protection) and `idmcassetdocumentation` (35 read-only idmc_* tools that document agents, connections, ingestion, mappings, mapplets, templates, runtimes, source control and taskflows). October also added get_asset_lineage to `cdgccatalogdiscovery`, four certification, rating, group and stakeholder writes to `cdgccatalogenrichment`, and ten object browse, metadata and preview tools to `connectionmanagement` (18 tools). The registry does not say what your org exposes, and calling a server still needs a credential (an unauthenticated initialize answered 401): use it for the catalog, then the org registry and tools/list ([L-MCP-001](../claire-mcp/L-MCP-001.md)). Its status 'active' is not GA: Troubleshooting is still a documented preview. No October server authors, deploys or publishes anything that [L-MCP-003](../claire-mcp/L-MCP-003.md) lists. Refines [L-MCP-119](../claire-mcp/L-MCP-119.md) and [L-MCP-131](../claire-mcp/L-MCP-131.md).

# Evidence

GET of the public registry on the dm-us domain: 200, metadata.count 23, entries published 2026-11-11 to 2026-11-16; unauthenticated initialize on one server: 401 (2026-11-19); October 2026 What's New and the 23 server pages read the same day[^evidence]

[^evidence]: Field evidence
