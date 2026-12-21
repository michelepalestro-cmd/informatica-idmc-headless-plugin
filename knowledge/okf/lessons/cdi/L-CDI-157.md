---
type: "IDMC Lesson"
title: "Booleans land as 'true'/'false' strings through the copy template"
description: "Through `dsst__copy_data_new_tgt`, PostgreSQL booleans land in BigQuery as STRING values `'true'`/`'false'`."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-157"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Booleans land as 'true'/'false' strings through the copy template

Through `dsst__copy_data_new_tgt`, PostgreSQL booleans land in BigQuery as STRING values `'true'`/`'false'`. Cast them in the next layer. A synthesized mapping reading PostgreSQL through JDBC rendered booleans as `'t'`/`'f'` and needed an Expression to match.

# Evidence

observed in landed tables; a JDBC read in a synthesized mapping rendered 't'/'f' (2026-09-29)[^evidence]

[^evidence]: Field evidence
