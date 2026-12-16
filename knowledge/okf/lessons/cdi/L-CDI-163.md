---
type: "IDMC Lesson"
title: "The PostgreSQL connector truncates text and cannot land jsonb: land from ::text views"
description: "The native PostgreSQL connector types text as `string(255)` and cannot land `jsonb` or `json`."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-163"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The PostgreSQL connector truncates text and cannot land jsonb: land from ::text views

The native PostgreSQL connector types text as `string(255)` and cannot land `jsonb` or `json`. Create a view in a dedicated source schema that selects every column, with `jsonb::text` for the JSON ones, and land from `<schema>/VIEW/<table>` into JSON-typed warehouse columns. Tables without such columns land from `public/TABLE/<table>`. The views are additive and reversible.

# Evidence

long-text parity checks passed after the switch[^evidence]

[^evidence]: Field evidence
