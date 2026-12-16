---
type: "IDMC Lesson"
title: "BigQuery V2 Simple mode rejected JSON columns in July; JSON targets worked in September"
description: "In July 2026, mappings reading a JSON column, or writing a JSON-typed target column from a STRING source, failed in Simple mode with 'table contains [JSON] data type incompatible with [Simple] connection mode'; the fix…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-043"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# BigQuery V2 Simple mode rejected JSON columns in July; JSON targets worked in September

In July 2026, mappings reading a JSON column, or writing a JSON-typed target column from a STRING source, failed in Simple mode with 'table contains [JSON] data type incompatible with [Simple] connection mode'; the fix was a STRING cast in the source query or a STRING target column. In September 2026, on another org and pod, template mapping tasks (Bulk write) wrote full text into pre-created JSON target columns ([L-CONN-044](../connections/L-CONN-044.md)). The difference may be the connector build or the mapping path; test on your pod before choosing.

# Evidence

Task failures fixed by STRING casts (2026-07-04/06); JSON targets written (2026-09-24)[^evidence]

[^evidence]: Field evidence
