---
type: "IDMC Lesson"
title: "The DBMI task lifecycle is fully headless: create, deploy, start, stop, resume, undeploy"
description: "On `https://<pod>-ing.<domain>.informaticacloud.com` with `IDS-SESSION-ID: <v2 icSessionId>`: `POST /dbmi/public/api/v2/task/create` (plain task JSON) returns 200/201 `{taskId, frsId}`; `POST /dbmi/public/api/v2/task/de…"
tags: ["dbmi-cdc", "overturned"]
x-idmc-id: "L-DBMI-003"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The DBMI task lifecycle is fully headless: create, deploy, start, stop, resume, undeploy

On `https://<pod>-ing.<domain>.informaticacloud.com` with `IDS-SESSION-ID: <v2 icSessionId>`: `POST /dbmi/public/api/v2/task/create` (plain task JSON) returns 200/201 `{taskId, frsId}`; `POST /dbmi/public/api/v2/task/deploy/<taskId>` with `{}` returns 202 `data.jobId`; `POST /dbmi/public/api/v2/job/start|stop|resume|undeploy` takes `{"jobId":<n>}`; poll `GET /dbmi/api/v1/task/<taskId>/job` for `status` (`processing_deploy`, `deployed`, `running`, `stopped`, `failed`, `undeployed`, and `completed` for an initial load) and `runId` (the job id). The working helpers also sent `INFA-SESSION-ID` and `icSessionId` with the same value, and one early run used `Authorization: Bearer <jwt>` plus `IDS-SESSION-ID`, so the minimum header set was not isolated. Runs also show in `GET /api/v2/activity/activityLog`. Supersedes [L-DBMI-047](../dbmi-cdc/L-DBMI-047.md), [L-DBMI-048](../dbmi-cdc/L-DBMI-048.md).

# Evidence

initial load of 24 tables / 682,385 rows (2026-09-22); CDC tasks created, deployed and started 2026-09-26, 2026-09-28 and 2026-09-29, jobs running with 0 errors[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-DBMI-047](../dbmi-cdc/L-DBMI-047.md)
* [L-DBMI-048](../dbmi-cdc/L-DBMI-048.md)
