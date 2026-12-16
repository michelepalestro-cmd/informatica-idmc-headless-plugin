---
type: "IDMC Lesson"
title: "When the data gateway licence lands, the service deploys to every agent by itself and 'Query the data' starts working"
description: "A new licence entry appeared on the org, and within about 10 minutes every Secure Agent of the org listed a new engine `IDMC_Data_Gateway_Service` RUNNING."
tags: ["claire-mcp", "works"]
x-idmc-id: "L-MCP-090"
x-idmc-kind: "WORKS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# When the data gateway licence lands, the service deploys to every agent by itself and 'Query the data' starts working

A new licence entry appeared on the org, and within about 10 minutes every Secure Agent of the org listed a new engine `IDMC_Data_Gateway_Service` RUNNING. Nobody selected a service (it is a licence package, [L-AGENT-097](../agent/L-AGENT-097.md)), and one restart cycle followed within 20 minutes. CLAIRE GPT 'Query the data' then answered on warehouse tables and views: a top-N list, failing checks with their business risk, counts per category as a chart, and data distributions. The numbers were identical to the warehouse. When a name exists as both a table and a view, CLAIRE asks which one, so answer 'The Table' (or 'The View'). A prompt that said 'view <name>' missed twice because the search surfaced other assets. Watch the org's licence list on a schedule and diff it, rather than waiting on the agents.

# Evidence

A licence change seen by a 10-minute watcher; the engine RUNNING on two agents; four NL-to-SQL prompts passed with warehouse-identical numbers[^evidence]

[^evidence]: Field evidence
