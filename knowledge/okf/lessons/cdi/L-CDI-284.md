---
type: "IDMC Lesson"
title: "A mapping task's $Source$.customQuery only takes effect when the mapping's source query is a parameter; on a fixed-source mapping the run executes the mapping's own query"
description: "Editing `$Source$.customQuery` on a v2 mapping task (GET, change, POST /api/v2/mttask/<id>) works for the copy-data template because its source is a parameter (L-CDI-021)."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-284"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A mapping task's $Source$.customQuery only takes effect when the mapping's source query is a parameter; on a fixed-source mapping the run executes the mapping's own query

Editing `$Source$.customQuery` on a v2 mapping task (GET, change, POST /api/v2/mttask/<id>) works for the copy-data template because its source is a parameter ([L-CDI-021](../cdi/L-CDI-021.md)). On a mapping whose source query is fixed in the mapping, the task's copy can be edited without an error but the run reads the mapping's query, much like the fixed target object a task copies ([L-CDI-271](../cdi/L-CDI-271.md)). This is how a generated build ended with one mapping per source table (357 mappings for 354 tasks). For one mapping over many sources, make the query an in-out parameter used as the Source query (for example `$$SRC_SQL`) or a parameterized source object, then vary it per run (the task's currentValue, [L-CDI-265](../cdi/L-CDI-265.md), or a parameter file for long SQL, next lesson).

# Evidence

Test runs of one capture task before and after its mapping gained an in-out query parameter; audit of a 357-mapping generated build (2026-11-01)[^evidence]

[^evidence]: Field evidence
