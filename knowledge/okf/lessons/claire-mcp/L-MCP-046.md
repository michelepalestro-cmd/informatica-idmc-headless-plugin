---
type: "IDMC Lesson"
title: "Design patterns from a working custom IDMC MCP fleet"
description: "Split servers per product; keep servers stateless with an on-disk session cache (a cold call takes 6-8 s, a warm one about 0 s); keep two token tiers, the identity session (about 8 h) and the JWT (30 min) auto-refreshed…"
tags: ["claire-mcp", "process", "403"]
x-idmc-id: "L-MCP-046"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Design patterns from a working custom IDMC MCP fleet

Split servers per product; keep servers stateless with an on-disk session cache (a cold call takes 6-8 s, a warm one about 0 s); keep two token tiers, the identity session (about 8 h) and the JWT (30 min) auto-refreshed from it, and cache both; store credentials as one vault item per role, so that a 403 becomes a login choice; call a tool directly for simple queries (3-5 s) instead of spawning an agent (about 8 s).

# Evidence

Measured timings reported in the fleet document[^evidence]

[^evidence]: Field evidence
