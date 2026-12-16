---
type: "IDMC Lesson"
title: "A never-browsed PostgreSQL connection cannot resolve source objects over REST"
description: "Tasks over a REST-created PostgreSQL connection failed to find objects, so a UI browse, catalog seeding or a flat-file source was thought necessary."
tags: ["connections", "wall"]
x-idmc-id: "L-CONN-084"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
status: "deprecated"
superseded_by: "/lessons/connections/L-CONN-028.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A never-browsed PostgreSQL connection cannot resolve source objects over REST

Tasks over a REST-created PostgreSQL connection failed to find objects, so a UI browse, catalog seeding or a flat-file source was thought necessary. The object path format was the cause. Was believed 2026-09-22; overturned by [L-CONN-028](../connections/L-CONN-028.md).

# Evidence

Tasks resolved with `<schema>/TABLE/<table>` (2026-09-23)[^evidence]

[^evidence]: Field evidence
