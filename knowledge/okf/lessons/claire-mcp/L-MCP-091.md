---
type: "IDMC Lesson"
title: "What CLAIRE GPT answers reliably, and what fails (2026-10-01 update)"
description: "Works: glossary terms and the terms linked to a table; per-table personal-data columns; catalog-wide classification search with the right wording (L-MCP-092); explaining a mapping in business terms and listing projects,…"
tags: ["claire-mcp", "overturned"]
x-idmc-id: "L-MCP-091"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# What CLAIRE GPT answers reliably, and what fails (2026-10-01 update)

Works: glossary terms and the terms linked to a table; per-table personal-data columns; catalog-wide classification search with the right wording ([L-MCP-092](../claire-mcp/L-MCP-092.md)); explaining a mapping in business terms and listing projects, folders and mappings ([L-MCP-093](../claire-mcp/L-MCP-093.md)); MDM business entities with their match and survivorship rules, and Data Marketplace collections ([L-MCP-113](../claire-mcp/L-MCP-113.md)); product how-to, including help about an asset found earlier in the conversation ([L-MCP-094](../claire-mcp/L-MCP-094.md)); executive briefs and trust verdicts of a table; comparing two tables or a table and a view (exact column diff); suggesting glossary terms for columns without creating them; ownership and certification, answered honestly as 'not provided'; view-level lineage ([L-MCP-107](../claire-mcp/L-MCP-107.md)); 'Query the data' on one warehouse asset, with numbers identical to the warehouse to the cent (group-bys, CASE buckets, window functions, text-to-number casts, 3-sigma outliers, projections); DQ score, low-score diagnosis and a grounded fix order ([L-MCP-095](../claire-mcp/L-MCP-095.md)); rules from a sentence or a policy file ([L-MCP-099](../claire-mcp/L-MCP-099.md)). Fails or is unreliable: discovery by business question without a table name ([L-MCP-103](../claire-mcp/L-MCP-103.md)); cross-table joins ([L-MCP-100](../claire-mcp/L-MCP-100.md)); job-level and SaaS lineage ([L-MCP-107](../claire-mcp/L-MCP-107.md)); governance counts and 'terms with no linked assets'; data dictionary generation ([L-MCP-106](../claire-mcp/L-MCP-106.md)); 'show me the SQL' ([L-MCP-102](../claire-mcp/L-MCP-102.md)); mapping generation into a new target ([L-MCP-108](../claire-mcp/L-MCP-108.md)); PostgreSQL data queries (by design, [L-MCP-114](../claire-mcp/L-MCP-114.md)). Pass rates per lane were about 54-64% single-shot, so rehearse every prompt ([L-MCP-054](../claire-mcp/L-MCP-054.md)).

# Evidence

About 190 recorded runs in fresh conversations across three test lanes (catalog, analytics, DQ), every data answer checked against the warehouse[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-058](../claire-mcp/L-MCP-058.md)
