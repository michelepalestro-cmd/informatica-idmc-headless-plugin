---
type: "IDMC Lesson"
title: "Mappings are catalog assets once Data Integration metadata is scanned: explain them by name, and name the folder when variants exist"
description: "With the org's Data Integration metadata in the catalog, 'Explain in business terms what the mapping <mapping> does, step by step.' returns the mapping's stages in business language, 'List all projects and folders in Da…"
tags: ["claire-mcp", "overturned"]
x-idmc-id: "L-MCP-093"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Mappings are catalog assets once Data Integration metadata is scanned: explain them by name, and name the folder when variants exist

With the org's Data Integration metadata in the catalog, 'Explain in business terms what the mapping <mapping> does, step by step.' returns the mapping's stages in business language, 'List all projects and folders in Data Integration.' and 'Which mappings are in the <folder> folder?' list the inventory (25 per answer), and 'Show all mappings and mapping tasks in Data Integration.' lists mappings but no mapping tasks. When variants share a stem (v2, v2b, v2c), CLAIRE asks which one or answers from product docs: add 'in the <folder> folder'. A mapping that is not scanned is 'not found'. Mapping and job lineage still answer 'This asset has no lineage' ([L-MCP-107](../claire-mcp/L-MCP-107.md)), and 'which mapping tasks write to <object>' still fails. This overturns 'mapping tasks by name are not catalog assets' in [L-MCP-058](../claire-mcp/L-MCP-058.md) for mappings; classic mapping tasks are still not found.

# Evidence

'Explain the mapping' passed 7 of 9 runs, 2 of 2 with the folder named; folder and project listings 4 of 4[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-058](../claire-mcp/L-MCP-058.md)
