---
type: "IDMC Lesson"
title: "CLAIRE GPT answer times, and the hangs to re-ask"
description: "Catalog answers take 29-114 s (median about 54 s); single 'Query the data' answers 53-195 s (typically 70-105 s), plus about 35 s when CLAIRE asks 'table or view?'; rule generation 3-7 minutes; file cleansing 6-9 minute…"
tags: ["claire-mcp", "perf", "405"]
x-idmc-id: "L-MCP-110"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT answer times, and the hangs to re-ask

Catalog answers take 29-114 s (median about 54 s); single 'Query the data' answers 53-195 s (typically 70-105 s), plus about 35 s when CLAIRE asks 'table or view?'; rule generation 3-7 minutes; file cleansing 6-9 minutes. Some runs hang on 'Mapping identified concepts...' or 'Generating queries...' until about 405 s or a CLAIRE timeout message: stop waiting at about 6 minutes and re-ask in a new conversation. The managed MCP routes answer the same prompts in 28-80 s ([L-MCP-111](../claire-mcp/L-MCP-111.md)).

# Evidence

Timed runs: catalog median about 54 s; data 53-195 s; four hangs ended at about 405 s[^evidence]

[^evidence]: Field evidence
