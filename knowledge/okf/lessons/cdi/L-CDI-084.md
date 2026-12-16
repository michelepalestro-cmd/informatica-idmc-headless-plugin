---
type: "IDMC Lesson"
title: "Idempotent task upsert: look up by name, update in place with id and frsGuid"
description: "Cache `{name: id}` from `GET /api/v2/task?type=MTT` once per run."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-084"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Idempotent task upsert: look up by name, update in place with id and frsGuid

Cache `{name: id}` from `GET /api/v2/task?type=MTT` once per run. If the name exists: `GET /api/v2/mttask/<id>`, set `body.id=<id>` and `body.frsGuid=<current frsGuid>`, and `POST /api/v2/mttask/<id>`. Otherwise `POST /api/v2/mttask`, record the new id, and move and tag the new object. Require 200, and fail with the first 300 characters of any other answer.

# Evidence

repeated generator runs rewrote the same tasks and never duplicated one[^evidence]

[^evidence]: Field evidence
