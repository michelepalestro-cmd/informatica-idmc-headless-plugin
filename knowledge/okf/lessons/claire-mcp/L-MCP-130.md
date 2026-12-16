---
type: "IDMC Lesson"
title: "As of October 2026 there is no public mapping-creation MCP or mapping-design API: package export/import is still the only headless way to author CDI mappings"
description: "A public-web search on 2026-10-02 found no GA or preview record of a vendor MCP server or REST API that authors CDI mappings."
tags: ["claire-mcp", "fact"]
x-idmc-id: "L-MCP-130"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-02"}]
stale_after: "2027-01-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# As of October 2026 there is no public mapping-creation MCP or mapping-design API: package export/import is still the only headless way to author CDI mappings

A public-web search on 2026-10-02 found no GA or preview record of a vendor MCP server or REST API that authors CDI mappings. The docs list 20 shared MCP servers and none creates mappings; the Troubleshooting MCP reads mapping details but cannot write them; CLAIRE mapping generation exists only in the designer Copilot and the CLAIRE GPT Data Integration agent ('Open in Data Integration'). The only dated roadmap line is 'Agentic Integration - Q4 2026' (vendor press release, May 2026), plus a 'Data Integration Agent' described with no availability or MCP mention (Sept 2026 blog). When a vendor contact says a mapping MCP 'will be preferred', keep building with synthesized packages and `POST /public/core/v3/import` (or the asset-promotion MCP) and re-check the MCP registry each release. Refines [L-MCP-003](../claire-mcp/L-MCP-003.md).

# Evidence

Research subagent with web search and fetch, 2026-10-02: 20 shared servers in the docs; the headless What's New page (updated 2026-09-23) adds no mapping server[^evidence]

[^evidence]: Field evidence
