---
type: "IDMC Lesson"
title: "CLAIRE GPT role privileges and file limits (documented)"
description: "The predefined CLAIRE GPT User role grants: access to the CLAIRE GPT application, create transformation pipelines, data download, data exploration, data preview, run data profiling, run data quality, and read on connect…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-120"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT role privileges and file limits (documented)

The predefined CLAIRE GPT User role grants: access to the CLAIRE GPT application, create transformation pipelines, data download, data exploration, data preview, run data profiling, run data quality, and read on connections; add Designer to open, save and run generated mappings. File profiling accepts CSV or XLSX up to 25 MB and 10,000 rows x 50 columns, with row and column filters (honoured in tests). Scores cover the default dimensions only. Treat the chat as English-first: no language list is documented.

# Evidence

Vendor CLAIRE GPT administration and DQ agent documentation (July-August 2026)[^evidence]

[^evidence]: Field evidence
