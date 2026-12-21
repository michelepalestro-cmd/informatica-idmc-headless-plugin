---
type: "IDMC Lesson"
title: "PostgreSQL source objects need the <schema>/TABLE/<table> path; a cold catalog is not a blocker"
description: "For the native PostgreSQL connector as `$Source$`, the object path is `<schema>/TABLE/<table>` or `<schema>/VIEW/<view>`."
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-162"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# PostgreSQL source objects need the <schema>/TABLE/<table> path; a cold catalog is not a blocker

For the native PostgreSQL connector as `$Source$`, the object path is `<schema>/TABLE/<table>` or `<schema>/VIEW/<view>`. `public/<table>` fails with `SDK_APP_COM_20000` "Incorrect list of path is populated with size: 1". Bare names, `public.<table>`, quoted identifiers and `db.schema.table` give "Object(s) [X] not found": a cache-only lookup. With the right path, the adapter resolves the object at run time with no prior UI browse. The connection has no schema parameter.

# Evidence

33,106 rows landed with 0 errors once the path was right; PG statement logging had shown no query reaching the database before[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-178](../cdi/L-CDI-178.md)
