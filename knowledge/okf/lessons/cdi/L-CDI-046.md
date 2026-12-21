---
type: "IDMC Lesson"
title: "Minimal task bodies fail APP_13507; APP_13533 means no mappingId; update is POST /{id}, PUT is 405"
description: "`POST /api/v2/mttask` over a Copy Data template with a minimal body fails with `APP_13507`."
tags: ["cdi", "error", "403", "APP_13507", "APP_13533"]
x-idmc-id: "L-CDI-046"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Minimal task bodies fail APP_13507; APP_13533 means no mappingId; update is POST /{id}, PUT is 405

`POST /api/v2/mttask` over a Copy Data template with a minimal body fails with `APP_13507`. The body needs the full `$Source$` (`EXTENDED_SOURCE`) and `$Target$` (`TARGET`) parameter objects, so clone a working task. `403 APP_13533 "specify a mapping id"` means a mapping was being authored through the task API. Updating is `POST /api/v2/mttask/<id>` (the v2 idiom), and `PUT` returns 405.

# Evidence

APP_13507 on a minimal body; 403 APP_13533 without a mappingId; PUT 405 on both paths[^evidence]

[^evidence]: Field evidence
