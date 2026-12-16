---
type: "IDMC Lesson"
title: "ClickHouse through JDBC V2: read DateTime as text, write UInt16 from an integer port and UInt64 from decimal(20,0)"
description: "A custom-query source column of type DateTime64 failed at the first row: 'Error Occured for Transformation - <source> while writing the data to DTM Buffer - Timestamp format must be yyyy-mm-dd hh:mm:ss[.fffffffff]'."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-264"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ClickHouse through JDBC V2: read DateTime as text, write UInt16 from an integer port and UInt64 from decimal(20,0)

A custom-query source column of type DateTime64 failed at the first row: 'Error Occured for Transformation - <source> while writing the data to DTM Buffer - Timestamp format must be yyyy-mm-dd hh:mm:ss[.fffffffff]'. Select `toString(toDateTime(x, 'UTC'))` as a 19-character string and convert with `TO_DATE(s, 'YYYY-MM-DD HH24:MI:SS')` in an Expression. On the target side a ClickHouse UInt16 column needs an integer (INT32) port: a bigint port fails 'java.lang.Long cannot be cast to java.lang.Integer'; a UInt64 column takes decimal(20,0) (a bigint port fails 'java.lang.Long cannot be cast to java.math.BigDecimal'), and a non-nullable column rejects NULL ('Cannot set null to non-nullable column'). Float32 takes a double port. Newer evidence: [L-CDI-291](../cdi/L-CDI-291.md).

# Evidence

Each error reproduced on one task, then cleared by the change (2026-11-01)[^evidence]

[^evidence]: Field evidence
