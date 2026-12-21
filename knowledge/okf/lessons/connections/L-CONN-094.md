---
type: "IDMC Lesson"
title: "Snowflake writer: Post SQL runs only from the runtime attribute 'postsql', not from the transformation's Post SQL property"
description: "A Post SQL written in the target transformation's advanced property 'Post SQL' was silently skipped by the Snowflake Data Cloud writer (the run succeeded, the UPDATE never ran)."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-094"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-06"}]
stale_after: "2027-02-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Snowflake writer: Post SQL runs only from the runtime attribute 'postsql', not from the transformation's Post SQL property

A Post SQL written in the target transformation's advanced property 'Post SQL' was silently skipped by the Snowflake Data Cloud writer (the run succeeded, the UPDATE never ran). Putting the same SQL in the writer runtime attribute postsql (oprRuntimeAttributes; runtime display name 'Post SQL') made it run after the load. The writer's attribute list comes from GET /api/v2/connection/target/<connId>/metadata?objectName=<table>: UpdateMode, database, schema, warehouse, role, presql, postsql, batchrowsize, numberofstagingfiles, truncatetarget, additionalparam, tablename, rejectedfilepath, updateOverride. Use it for an SCD2 close-out (UPDATE ... FROM (a window over the table)); it runs even when the target loaded 0 rows.

# Evidence

One headless build of a multi-flow mapping (flat-file sources, Snowflake lookups and targets) on a Linux Secure Agent, adapter version 10.4 (build 872), five runs (2026-10-06)[^evidence]

[^evidence]: Field evidence
