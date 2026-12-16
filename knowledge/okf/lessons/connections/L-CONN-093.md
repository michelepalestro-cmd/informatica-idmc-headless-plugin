---
type: "IDMC Lesson"
title: "Snowflake Data Cloud objects in a generated mapping: path DB/SCHEMA/TABLE, type system TOOLKIT, native types varchar, number, date, timestampntz"
description: "A designer-built mapping's Snowflake Data Cloud target uses dataAdapter.typeSystem TOOLKIT and an object whose path, name and label are <DATABASE>/<SCHEMA>/<TABLE> (objectName = the table), objectType 'table', and objec…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-093"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-06"}]
stale_after: "2027-02-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Snowflake Data Cloud objects in a generated mapping: path DB/SCHEMA/TABLE, type system TOOLKIT, native types varchar, number, date, timestampntz

A designer-built mapping's Snowflake Data Cloud target uses dataAdapter.typeSystem TOOLKIT and an object whose path, name and label are <DATABASE>/<SCHEMA>/<TABLE> (objectName = the table), objectType 'table', and objectAttributes tableType = TABLE. Field native types are lower case: varchar, number, date, boolean, timestampntz (also timestamp). 'timestamp_ntz' is refused at session start ('Invalid Datatype: timestamp_ntz for field ...', then 'The DTM process terminated unexpectedly'). A generator's generic CCI path (no path rewrite) with these values imports valid and runs. The Snowflake writer bulk-loads through an internal stage: each target issues PUT + COPY, about 0.5 s of warehouse time per target for small loads, and all targets of one run share one warehouse resume. Custom-query lookups on the same connection work; use fully qualified <DB>.<SCHEMA>.<TABLE> names in the query.

# Evidence

One headless build of a multi-flow mapping (flat-file sources, Snowflake lookups and targets) on a Linux Secure Agent, adapter version 10.4 (build 872), five runs (2026-10-06)[^evidence]

[^evidence]: Field evidence
