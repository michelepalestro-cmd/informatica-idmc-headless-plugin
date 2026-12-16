---
type: "IDMC Lesson"
title: "Runtime environment create needs \"@type\":\"runtimeEnvironment\" (and \"@type\":\"agent\" per nested agent); PUT update 500s; DELETE works"
description: "`POST /api/v2/runtimeEnvironment` with `{\"name\":\"<name>\"}` alone answers 400 `APP_20149` 'Missing required request body: Malformed or missing request body.'; adding `\"@type\":\"runtimeEnvironment\"` (and `\"@type\":\"agent\"`…"
tags: ["agent", "gotcha", "400", "404", "500", "APP_20149", "CMN_001"]
x-idmc-id: "L-AGENT-130"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Runtime environment create needs "@type":"runtimeEnvironment" (and "@type":"agent" per nested agent); PUT update 500s; DELETE works

`POST /api/v2/runtimeEnvironment` with `{"name":"<name>"}` alone answers 400 `APP_20149` 'Missing required request body: Malformed or missing request body.'; adding `"@type":"runtimeEnvironment"` (and `"@type":"agent"` on each element of a nested `agents[]`) creates it (verified live). `PUT /api/v2/runtimeEnvironment/<id>` returned 500 `CMN_001` even with a full-object body, so renaming a group over v2 is not available. `DELETE /api/v2/runtimeEnvironment/<id>` returns 200. Lookup by name: `GET /api/v2/runtimeEnvironment/name/<name>`; `/public/core/v3/runtimeEnvironments` is 404 'No static resource'. Refines [L-AGENT-035](../agent/L-AGENT-035.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
