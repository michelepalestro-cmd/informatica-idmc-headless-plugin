---
type: "IDMC Lesson"
title: "search_assets NL mode silently drops filterSpec: diagnose zero results filter-first"
description: "NL mode ignores filterSpec, so switching to NL to rescue a zero-result filtered search hides the gap instead of revealing it."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-142"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# search_assets NL mode silently drops filterSpec: diagnose zero results filter-first

NL mode ignores filterSpec, so switching to NL to rescue a zero-result filtered search hides the gap instead of revealing it. On zero results with certified:true or classType applied, retry the same mode without the filter first: hits mean the asset exists but is uncertified or untyped (report UNCERTIFIED or UNTYPED). Only when the filter-free retry is also empty, switch modes (KEYWORD to NL with the user's phrasing, NL to KEYWORD on concrete nouns), then report an honest no-match.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
