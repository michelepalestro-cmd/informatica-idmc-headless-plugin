---
type: "IDMC Lesson"
title: "A fresh org already holds about 160 stock template assets; count real tasks with /api/v2/mttask"
description: "`GET /public/core/v3/objects` on a new org lists many stock add-on assets."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-002"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-06-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A fresh org already holds about 160 stock template assets; count real tasks with /api/v2/mttask

`GET /public/core/v3/objects` on a new org lists many stock add-on assets. They are templates, not user work. Count real tasks with `GET /api/v2/mttask`. `/api/v2/diTask` returned 404.

# Evidence

v3 object type counts (MAPPLET 48, DTEMPLATE 44, DMAPPLET 20, CLEANSE 18, DICTIONARY 15, PARSE 7) with 0 user mappings[^evidence]

[^evidence]: Field evidence
