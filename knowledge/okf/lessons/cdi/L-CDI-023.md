---
type: "IDMC Lesson"
title: "customQuery runs in the dialect of the source connection"
description: "The SQL in `$Source$.customQuery` runs on the source connection, so it must use that engine's dialect (GoogleSQL for BigQuery) even when the target is another warehouse."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-023"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# customQuery runs in the dialect of the source connection

The SQL in `$Source$.customQuery` runs on the source connection, so it must use that engine's dialect (GoogleSQL for BigQuery) even when the target is another warehouse. Half-translated queries that mix dialect-specific functions (`QUALIFY`, `REGEXP_CONTAINS` with raw strings) fail in both. Translate with an explicit map when the SQL must run elsewhere.

# Evidence

BigQuery 400 "Syntax error: Unexpected "[" ... escape with backtick"; gone after the fix[^evidence]

[^evidence]: Field evidence
