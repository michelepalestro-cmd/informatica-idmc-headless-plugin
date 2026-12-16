---
type: "IDMC Lesson"
title: "v3 export: includeDependencies belongs on each object; at the request root it answers 400 V3API_007"
description: "`POST /public/core/v3/export` with a top-level `includeDependencies` field next to `name` and `objects` answers 400 `V3API_007` 'Bad Request."
tags: ["migration", "error", "400"]
x-idmc-id: "L-MIG-124"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 export: includeDependencies belongs on each object; at the request root it answers 400 V3API_007

`POST /public/core/v3/export` with a top-level `includeDependencies` field next to `name` and `objects` answers 400 `V3API_007` 'Bad Request. Please check your request.' (envoy upstream time 3 ms, so it is a schema reject). Put the flag on every element instead: `{"name":"<n>","objects":[{"id":"<frsId>","includeDependencies":true}]}`. When a v3 write answers a bare V3API_007, log the exact request body; this client added a debug flag for that reason.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
