---
type: "IDMC Lesson"
title: "Flat-file connections work headless with type CSVFile"
description: "A native FLATFILE connection returns APP_10519 and a CCI 'Flat File' type returns 'no connector with type', which looked like a missing flat-file connector."
tags: ["connections", "overturned", "APP_10519"]
x-idmc-id: "L-CONN-065"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Flat-file connections work headless with type CSVFile

A native FLATFILE connection returns APP_10519 and a CCI 'Flat File' type returns 'no connector with type', which looked like a missing flat-file connector. A connection of type `CSVFile` created with `POST <serverUrl>/api/v2/connection`, bound to the agent's runtime environment, with the directory on the agent host in the top-level `database` field, tests green and works as a mapping-task source and target. FileIO, Sequential File and CSVFile appear among an org's licensed connector types.

# Evidence

Connection test green; a real run wrote 50 rows from PostgreSQL to CSV (2026-09-24)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CONN-081](../connections/L-CONN-081.md)
