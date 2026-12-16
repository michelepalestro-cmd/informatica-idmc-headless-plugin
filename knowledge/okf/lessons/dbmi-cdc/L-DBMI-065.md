---
type: "IDMC Lesson"
title: "DBMI job status: a GET with a JSON body {jobId} on the -ing host; the fallback is /dbmi/api/v1/job/<id>/metrics/v2"
description: "On `https://<pod>-ing.<domain>.informaticacloud.com`, `GET /dbmi/public/api/v2/job/status` with `Content-Type: application/json` and body `{\"jobId\": <n>}` returns status (Up and Running, Running with Warning, On Hold, S…"
tags: ["dbmi-cdc", "route", "404"]
x-idmc-id: "L-DBMI-065"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DBMI job status: a GET with a JSON body {jobId} on the -ing host; the fallback is /dbmi/api/v1/job/<id>/metrics/v2

On `https://<pod>-ing.<domain>.informaticacloud.com`, `GET /dbmi/public/api/v2/job/status` with `Content-Type: application/json` and body `{"jobId": <n>}` returns status (Up and Running, Running with Warning, On Hold, Stopped, Failed, Deploying, Aborted, Completed), errorMessage, lastAction, timings and jobConfig (taskMode UNLOAD/CDC/COMBINED, source and target connections). On a 404 (older pods), fall back to `GET /dbmi/api/v1/job/<id>/metrics/v2`. Job names end in the id (`dbmir_<name>_<jobId>`). DBMI jobs never appear in the v2 activity APIs. Refines [L-DBMI-002](../dbmi-cdc/L-DBMI-002.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
