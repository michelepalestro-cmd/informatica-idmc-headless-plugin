---
type: "IDMC Lesson"
title: "A numbered multi-intent prompt works for catalog tasks, not for analytics"
description: "'1."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-105"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A numbered multi-intent prompt works for catalog tasks, not for analytics

'1. Find the <system> table <table>. 2. List its personal data columns. 3. Show its downstream lineage. 4. List the business terms linked to it.' returned each task as its own card in all three runs, the most stable catalog shape tested. A numbered analytics prompt (top 10, counts per group, a bar chart) failed at discovery before any step ran. For analytics, chain single questions instead ([L-MCP-104](../claire-mcp/L-MCP-104.md)).

# Evidence

Numbered catalog prompt 3 of 3 (about 75 s); numbered analytics prompt 0 of 1[^evidence]

[^evidence]: Field evidence
