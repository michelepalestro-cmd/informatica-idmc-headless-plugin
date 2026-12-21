---
type: "IDMC Lesson"
title: "Name the system and the bare table: dotted names and unlinked business names are not found"
description: "CLAIRE GPT did not resolve dotted names such as dataset.table; 'Show the upstream lineage of the `<system>` table `<table>`' (bare name plus system) returned 5 upstream assets across 5 hops, with the producing task dire…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-056"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Name the system and the bare table: dotted names and unlinked business names are not found

CLAIRE GPT did not resolve dotted names such as dataset.table; 'Show the upstream lineage of the `<system>` table `<table>`' (bare name plus system) returned 5 upstream assets across 5 hops, with the producing task directly upstream. Naming a catalog source inside the prompt also broke search, and business-language names that differ from technical object names (for example a SaaS custom object with a legacy prefix) are not found unless a glossary term links them.

# Evidence

A lineage answer after rephrasing; the dotted form and business-name lookups failed[^evidence]

[^evidence]: Field evidence
