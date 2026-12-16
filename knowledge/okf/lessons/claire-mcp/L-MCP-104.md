---
type: "IDMC Lesson"
title: "Chained conversations work when every turn names its asset; refinements and 'Clear conversation memory' work"
description: "A conversation can carry a workstream: query, then 'Now show only <segment>.', then 'Show that as a bar chart.', then 'Write a short status update for <role> covering the numbers, the root sources and the top 3 fixes.'…"
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-104"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Chained conversations work when every turn names its asset; refinements and 'Clear conversation memory' work

A conversation can carry a workstream: query, then 'Now show only <segment>.', then 'Show that as a bar chart.', then 'Write a short status update for <role> covering the numbers, the root sources and the top 3 fixes.' Chains that re-named the asset in every turn passed every run; a first-turn discovery miss poisons the following turns, so check turn one. Follow-ups take 20-75 s each, and a 4-turn chain about 3.5-4 minutes. 'Clear conversation memory' (prompt or icon) works: it replies that memory is cleared, keeps the visible history, and answers the next independent question correctly. The older rule of one prompt per conversation ([L-MCP-054](../claire-mcp/L-MCP-054.md)) still applies to independent questions.

# Evidence

18 chained conversations: 11 full passes, 45 of 59 turns; chains that named the asset every turn passed 3 of 3[^evidence]

[^evidence]: Field evidence
