---
type: "IDMC Lesson"
title: "Verb conventions differ by plane: POST-to-id on v2, POST-then-poll for jobs, empty-POST verb probes"
description: "On the v2 plane an update is a POST of the full object to `/api/v2/<resource>/<id>`; elsewhere the idiom is DELETE and re-POST, except where a PUT is proven."
tags: ["auth", "law", "405", "422", "500"]
x-idmc-id: "L-AUTH-015"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Verb conventions differ by plane: POST-to-id on v2, POST-then-poll for jobs, empty-POST verb probes

On the v2 plane an update is a POST of the full object to `/api/v2/<resource>/<id>`; elsewhere the idiom is DELETE and re-POST, except where a PUT is proven. PATCH is meaningful mainly in MDM (`entity`, `entity-xref`) and the CDGC content API. Long operations are POST-to-start then GET-to-poll (export, import, metering, scans, CAI publish), and a GET on the starter returns 405 (for example `GET /saas/public/core/v3/export`). There is no HEAD or OPTIONS: probe a write verb with an empty POST (400, 415, 422 or a null-field 500 means the verb exists; 405 means it does not).

# Evidence

July route corpus and live empty-POST probes (2026-07-25/26)[^evidence]

[^evidence]: Field evidence
