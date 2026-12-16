---
type: "IDMC Lesson"
title: "MCP costs 0.25-0.65 s more than REST per call for the same read"
description: "Same warm session, median of three, the same read both ways: list connections REST 0.39 s vs MCP 0.73 s; test connection 1.30 vs 1.94 s; v3 objects search (5 mappings) 0.28 vs 0.54 s; activity log (5 rows) 0.24 vs 0.63…"
tags: ["claire-mcp", "perf"]
x-idmc-id: "L-MCP-159"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-11-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-20"}]
stale_after: "2027-03-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MCP costs 0.25-0.65 s more than REST per call for the same read

Same warm session, median of three, the same read both ways: list connections REST 0.39 s vs MCP 0.73 s; test connection 1.30 vs 1.94 s; v3 objects search (5 mappings) 0.28 vs 0.54 s; activity log (5 rows) 0.24 vs 0.63 s; list agents 0.20 vs 0.43 s. MCP was 1.5-2.6x slower and its payloads 4-8% larger (envelope). Across about 145 managed calls, read-only tools answered in 0.4-2 s, test_connection in about 2 s, preview in 1.6-5.4 s and the CLAIRE agents in 13-36 s. For loops and bulk use REST; one MCP call is fast enough for an operator agent.

# Evidence

Proven 2026-11-20: timed side by side in one org, 30 timed calls[^evidence]

[^evidence]: Field evidence
