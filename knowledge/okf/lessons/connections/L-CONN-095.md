---
type: "IDMC Lesson"
title: "A lookup on a Snowflake NUMBER column must be a decimal port: a bigint port fails with 'BigDecimal cannot be cast to java.lang.Long'"
description: "Snowflake NUMBER values (also NUMBER(9,0) and aggregates such as MAX(version)) reach the DTM as java.math.BigDecimal."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-095"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-06"}]
stale_after: "2027-02-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A lookup on a Snowflake NUMBER column must be a decimal port: a bigint port fails with 'BigDecimal cannot be cast to java.lang.Long'

Snowflake NUMBER values (also NUMBER(9,0) and aggregates such as MAX(version)) reach the DTM as java.math.BigDecimal. A lookup return port typed bigint (javaType java.lang.Long) fails the run at the first matching row: 'Error Occured for Transformation - ISourceNode.. while writing the data to DTM Buffer - java.math.BigDecimal cannot be cast to java.lang.Long'. It passed while the lookup table was empty, so the failure shows up only on a later run. Declare the port decimal(19,0) and convert with TO_BIGINT in the expression. Writing a bigint field into a NUMBER target column works.

# Evidence

One headless build of a multi-flow mapping (flat-file sources, Snowflake lookups and targets) on a Linux Secure Agent, adapter version 10.4 (build 872), five runs (2026-10-06)[^evidence]

[^evidence]: Field evidence
