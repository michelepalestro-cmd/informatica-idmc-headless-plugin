---
type: "IDMC Lesson"
title: "Ingest 400 signatures: a wrapped body, an integer trustScore, a field that is not in the model"
description: "A body wrapped in `fields`/`attributes`/`record` returns 400 \"not allowed by the data model\"; an integer `trustScore` returns 400 \"Enter a valid [null]\"; a field that is not in the model (for example a computed or inven…"
tags: ["mdm", "error", "400"]
x-idmc-id: "L-MDM-020"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Ingest 400 signatures: a wrapped body, an integer trustScore, a field that is not in the model

A body wrapped in `fields`/`attributes`/`record` returns 400 "not allowed by the data model"; an integer `trustScore` returns 400 "Enter a valid [null]"; a field that is not in the model (for example a computed or invented field) returns 400. Fix the body; a 400 here also proves the entity is deployed.

# Evidence

400s during the contract discovery, then 201 (2026-07-08)[^evidence]

[^evidence]: Field evidence
