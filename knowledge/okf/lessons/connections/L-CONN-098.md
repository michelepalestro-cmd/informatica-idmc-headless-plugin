---
type: "IDMC Lesson"
title: "The Snowflake SQL API returns large results in partitions; a client that reads only the first response truncates silently"
description: "POST /api/v2/statements returns partition 0 only, with resultSetMetaData.partitionInfo listing the rest; fetch them with GET /api/v2/statements/<handle>?partition=<n>."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-098"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Snowflake SQL API returns large results in partitions; a client that reads only the first response truncates silently

POST /api/v2/statements returns partition 0 only, with resultSetMetaData.partitionInfo listing the rest; fetch them with GET /api/v2/statements/<handle>?partition=<n>. A helper that reads data from the first response saw ~2,300 of ~3,300 query-history rows, which made a cost meter under-report spend for hours. Either page through the partitions or push the aggregation into SQL so the answer is one row.

# Evidence

One cost-meter script against a Snowflake trial account; fixed by aggregating in SQL (one result row).[^evidence]

[^evidence]: Field evidence
