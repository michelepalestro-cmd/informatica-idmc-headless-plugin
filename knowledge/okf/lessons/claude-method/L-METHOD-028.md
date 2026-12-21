---
type: "IDMC Lesson"
title: "Vary the Content-Type before declaring an upload route absent"
description: "A write route has two axes."
tags: ["claude-method", "law", "400", "404"]
x-idmc-id: "L-METHOD-028"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Vary the Content-Type before declaring an upload route absent

A write route has two axes. On `POST /public/core/v3/import/package` one org answered `application/json` with `404 MigrationSvc_025`, `application/zip` and `application/octet-stream` with `415`, and `multipart/form-data` with `400 MigrationSvc_030` (handler reached). Try `application/json`, `multipart/form-data`, `application/zip` and `application/octet-stream`; only `405` on every encoding is a verdict. The JSON 404 is the dangerous cell because it reads as "wrong path".

# Evidence

A four-encoding matrix on one org; a false 'the clone path is closed' conclusion had come from the JSON 404[^evidence]

[^evidence]: Field evidence
