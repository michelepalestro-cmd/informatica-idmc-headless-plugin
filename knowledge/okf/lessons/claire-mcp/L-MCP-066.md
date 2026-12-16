---
type: "IDMC Lesson"
title: "Make CLAIRE answer business questions: glossary context, linked terms, curated descriptions"
description: "Build a glossary domain whose description states the company, what it does and its goal; add a term for every business concept (and one explaining legacy technical names); link each term to its physical assets (tables,…"
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-066"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Make CLAIRE answer business questions: glossary context, linked terms, curated descriptions

Build a glossary domain whose description states the company, what it does and its goal; add a term for every business concept (and one explaining legacy technical names); link each term to its physical assets (tables, columns, SaaS objects); and write curated descriptions on catalog sources, databases and schemas, and also in the source system (warehouse dataset and view descriptions) so that rescans carry them. Script it idempotently with a term-id registry and an undo JSON before every change, then test with a fixed question set.

# Evidence

18 of 18 CLAIRE test questions answered correctly afterwards[^evidence]

[^evidence]: Field evidence
