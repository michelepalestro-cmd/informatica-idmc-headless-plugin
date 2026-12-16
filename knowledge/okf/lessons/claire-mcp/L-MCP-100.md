---
type: "IDMC Lesson"
title: "'Query the data' keeps one asset in scope: cross-table joins fail"
description: "A question that needs two assets ends with one asset in the 'scope context': '<asset2> ..."
tags: ["claire-mcp", "wall"]
x-idmc-id: "L-MCP-100"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Query the data' keeps one asset in scope: cross-table joins fail

A question that needs two assets ends with one asset in the 'scope context': '<asset2> ... not available in the provided scope context. Only <asset1> is present', or CLAIRE asks which one is the main dataset and then drifts to another source. Naming the join columns or answering 'use both' did not help. Pre-join the data in a cataloged view and ask about that view. In a chain, a follow-up that hops to a second asset re-runs discovery and often misses.

# Evidence

0 of 4 join prompts, with the columns named and with 'use both views' follow-ups[^evidence]

[^evidence]: Field evidence
