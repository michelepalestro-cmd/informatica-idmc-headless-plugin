---
type: "IDMC Lesson"
title: "Legacy duplicate catalog sources confuse CLAIRE: purge them"
description: "When the catalog still holds old sources with the same table names (a second copy of a table, stale mart copies), CLAIRE GPT picks the wrong asset for PII, lineage and impact questions."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-064"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Legacy duplicate catalog sources confuse CLAIRE: purge them

When the catalog still holds old sources with the same table names (a second copy of a table, stale mart copies), CLAIRE GPT picks the wrong asset for PII, lineage and impact questions. Purge the legacy sources, include-filter the live ones (with Metadata Change Option = Delete before a rescan), and retest.

# Evidence

Run 1 was confused; run 2, after the purge, passed the glossary and PII questions[^evidence]

[^evidence]: Field evidence
