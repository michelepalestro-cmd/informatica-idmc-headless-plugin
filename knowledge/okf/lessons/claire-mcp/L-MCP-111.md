---
type: "IDMC Lesson"
title: "The managed agent MCP routes answer CLAIRE GPT's questions headless, with the same answers as the UI"
description: "`datamanagementorchestrator.orchestrate` returned the same DQ score breakdown, unscored-table lists and diagnosis as the CLAIRE GPT UI; `orchestrate_master_data_analysis` returned MDM entities and match rules; `dataexpl…"
tags: ["claire-mcp", "overturned"]
x-idmc-id: "L-MCP-111"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The managed agent MCP routes answer CLAIRE GPT's questions headless, with the same answers as the UI

`datamanagementorchestrator.orchestrate` returned the same DQ score breakdown, unscored-table lists and diagnosis as the CLAIRE GPT UI; `orchestrate_master_data_analysis` returned MDM entities and match rules; `dataexplorationagent.data_explore` (with `name` and `external_id`) answered natural-language data questions with a chart and an SQL citation. They are faster (28-80 s vs 50-130 s in the UI) and leave no conversation in the shared UI list. Plans come back as a plan to approve, not executed, and a mapping request stops at 'Table or View?'. On an unprofiled table, `orchestrate` runs its own read-only profiling SQL through the gateway (no catalog job). Mechanics: [L-MCP-112](../claire-mcp/L-MCP-112.md). This overturns 'NL-to-SQL has no headless invocation route' in [L-MCP-053](../claire-mcp/L-MCP-053.md); the CLAIRE GPT chat itself still has no public API ([L-MCP-051](../claire-mcp/L-MCP-051.md)).

# Evidence

13 calls on orchestrate, orchestrate_master_data_analysis, data_explore and the DQ agent: 11 PASS, 2 plan-only; answers compared with the UI for the same prompts[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-053](../claire-mcp/L-MCP-053.md)
