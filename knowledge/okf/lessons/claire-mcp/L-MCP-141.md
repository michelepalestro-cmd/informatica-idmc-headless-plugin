---
type: "IDMC Lesson"
title: "search_assets KEYWORD mode matches token by token: a multi-word phrase returns 0"
description: "A multi-word compound such as 'sales revenue' sent as one KEYWORD query returns zero results."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-141"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# search_assets KEYWORD mode matches token by token: a multi-word phrase returns 0

A multi-word compound such as 'sales revenue' sent as one KEYWORD query returns zero results. Either split it into single-word KEYWORD searches issued in parallel, or send the whole phrase in NL mode when the words form one concept ('customer lifetime value'). Question-shaped and fitness-shaped prompts and generic type words also belong in NL mode; concrete nouns and asset names belong in KEYWORD mode.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
