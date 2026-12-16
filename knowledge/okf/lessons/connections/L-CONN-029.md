---
type: "IDMC Lesson"
title: "The PostgreSQL connector types text as string(255) and cannot land jsonb"
description: "In template mapping tasks the native PostgreSQL connector typed every string as string(255) and truncated longer values silently, and it cannot land `jsonb`/`json`; field-precision overrides through v2 `overriddenFields…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-029"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The PostgreSQL connector types text as string(255) and cannot land jsonb

In template mapping tasks the native PostgreSQL connector typed every string as string(255) and truncated longer values silently, and it cannot land `jsonb`/`json`; field-precision overrides through v2 `overriddenFields` returned 400. For such tables create a PostgreSQL view in a source schema that selects every column with `jsonb::text` and land from `<schema>/VIEW/<table>`; on a BigQuery target also use a JSON-typed column ([L-CONN-044](../connections/L-CONN-044.md)). Views are additive and reversible (`DROP SCHEMA <schema> CASCADE`).

# Evidence

585-char values survived only to a flat-file diagnostic target; views plus JSON columns kept full text (2026-09-23 to 2026-09-26)[^evidence]

[^evidence]: Field evidence
