---
type: "IDMC Lesson"
title: "v3 MTT object rows lack the mapping reference: enrich with GET /api/v2/mttask/name/<name>; taskflow by-name reads fail on modern pods"
description: "`/public/core/v3/objects?q=type=='MTT'` does not return which mapping a task runs; `GET <serverUrl>/api/v2/mttask/name/<urlencoded name>` (icSessionId) adds `mappingId`, `mappingName` and `connectionId`, the bridge from…"
tags: ["cdi", "route", "403"]
x-idmc-id: "L-CDI-318"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 MTT object rows lack the mapping reference: enrich with GET /api/v2/mttask/name/<name>; taskflow by-name reads fail on modern pods

`/public/core/v3/objects?q=type=='MTT'` does not return which mapping a task runs; `GET <serverUrl>/api/v2/mttask/name/<urlencoded name>` (icSessionId) adds `mappingId`, `mappingName` and `connectionId`, the bridge from task to mapping lineage. For a taskflow's step graph the client probes `/public/core/v3/objects/<guid>`, `/api/v2/taskflow/name/<name>` and `/api/v2/workflow/name/<name>` (legacy, 403 on most modern tenants) and notes these fail on modern pods, so it falls back to a v3 export of the TASKFLOW, submitting all taskflow GUIDs in one export job and parsing `<eventContainer>/<service>/<link>`.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
