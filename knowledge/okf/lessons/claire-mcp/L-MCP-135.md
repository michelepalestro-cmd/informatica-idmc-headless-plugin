---
type: "IDMC Lesson"
title: "The vendor's Claude plugin source ships empty MCP URLs: in Claude Code, supply your pod's server URLs yourself"
description: "The source of the vendor plugin 'informatica-for-claude-platform' (version 1.0.0, Apache-2.0, published through the claude-plugins-official marketplace: `/plugin install informatica-for-claude-platform@claude-plugins-of…"
tags: ["claire-mcp", "fact"]
x-idmc-id: "L-MCP-135"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The vendor's Claude plugin source ships empty MCP URLs: in Claude Code, supply your pod's server URLs yourself

The source of the vendor plugin 'informatica-for-claude-platform' (version 1.0.0, Apache-2.0, published through the claude-plugins-official marketplace: `/plugin install informatica-for-claude-platform@claude-plugins-official`) holds one skill, catalog-and-data-discovery, and a `.mcp.json` with two http servers, informatica-catalog-discovery and informatica-data-exploration, whose `url` is an empty string. plugin.json has no userConfig, so nothing prompts for a tenant host, and the repo's own notes call the plugin a scaffold with no build or tests. In Claude Desktop and Cowork the organization connectors supply the URLs ([L-MCP-123](../claire-mcp/L-MCP-123.md)); in Claude Code the servers do nothing until you add `https://mcp.<domain>.informaticacloud.com/mcp-servers/public/cdgccatalogdiscovery` and `.../dataexplorationagent` yourself, with a credential ([L-MCP-132](../claire-mcp/L-MCP-132.md)). It covers catalog discovery and data questions only: no jobs, connections, agents, deploy or DQ. Its skill is still worth reading for the tool contract ([L-MCP-134](../claire-mcp/L-MCP-134.md)). Refines [L-MCP-123](../claire-mcp/L-MCP-123.md).

# Evidence

Public repository of the vendor's Claude plugins, last commit 2026-09-15, read 2026-11-19 (plugin.json, .mcp.json, README, CLAUDE.md, the one skill)[^evidence]

[^evidence]: Field evidence
