---
type: "IDMC Lesson"
title: "A Snowflake BINARY column cannot feed a CDI source ('Unknown native type'): keep the bytes as base64 text"
description: "A mapping whose Snowflake source (a view) exposed a BINARY column failed with 'Unknown native type' for that field."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-113"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Snowflake BINARY column cannot feed a CDI source ('Unknown native type'): keep the bytes as base64 text

A mapping whose Snowflake source (a view) exposed a BINARY column failed with 'Unknown native type' for that field. The same bytes kept as base64 text in a VARCHAR(16777216) column read fine and decode in an Expression with DEC_BASE64 ([L-CDI-244](../cdi/L-CDI-244.md)). Check large values inside the warehouse, for example `SHA2(BASE64_DECODE_BINARY(<col>))` against the file's SHA-256, not through the SQL API: the API splits a large result into partitions (`resultSetMetaData.partitionInfo`, more pages with `?partition=<n>`), and a client that reads only the first response sees part of it.

# Evidence

the BINARY source failed; base64 text read and decoded; both documents' hashes matched inside the warehouse (2026-10-13)[^evidence]

[^evidence]: Field evidence
