---
type: "IDMC Lesson"
title: "PostgreSQL object paths are <schema>/TABLE/<table> or <schema>/VIEW/<view>"
description: "As `$Source$` (or target) object of a task, the native PostgreSQL connector wants `<schema>/TABLE/<table>` or `<schema>/VIEW/<view>`."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-028"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# PostgreSQL object paths are <schema>/TABLE/<table> or <schema>/VIEW/<view>

As `$Source$` (or target) object of a task, the native PostgreSQL connector wants `<schema>/TABLE/<table>` or `<schema>/VIEW/<view>`. `public/<table>` fails with SDK_APP_COM_20000 'Incorrect list of path is populated with size: 1' (parsed as a live browse path), and bare names, `schema.table`, quoted identifiers or `db.schema.table` give 'Object(s) [X] not found' (a cache-only lookup; database statement logging showed no query arrived). With the right path the adapter resolves the object at run time, even on a connection created over REST and never browsed in the UI.

# Evidence

Task ran with the path form; database logs showed no query for the failing forms (2026-09-22/23)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CONN-084](../connections/L-CONN-084.md)
