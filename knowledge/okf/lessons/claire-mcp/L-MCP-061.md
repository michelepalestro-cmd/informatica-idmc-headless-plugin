---
type: "IDMC Lesson"
title: "CLAIRE GPT data exploration runs on BigQuery, not on PostgreSQL"
description: "CLAIRE GPT executed natural-language questions against BigQuery (row counts, group-bys, joins) and answered lineage questions, but PostgreSQL data queries are not supported ('data exploration is not supported for Postgr…"
tags: ["claire-mcp", "wall"]
x-idmc-id: "L-MCP-061"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT data exploration runs on BigQuery, not on PostgreSQL

CLAIRE GPT executed natural-language questions against BigQuery (row counts, group-bys, joins) and answered lineage questions, but PostgreSQL data queries are not supported ('data exploration is not supported for PostgreSQL sources'); PG tables are found and described only. Point data questions at warehouse tables.

# Evidence

Answers matched BigQuery; PG queries unsupported (2026-09-25/26)[^evidence]

[^evidence]: Field evidence
