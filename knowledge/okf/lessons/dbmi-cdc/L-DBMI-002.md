---
type: "IDMC Lesson"
title: "Read the `-ing` host's answers: a typed error is a live handler, `No static resource` is an absent route"
description: "`GET https://<pod>-ing.<domain>.informaticacloud.com/dbmi/public/api/v2/task/details` with a bogus id returns `{errorCode:404, errorMessage:'DBMI_TASK_WAS_NOT_FOUND'}`: a live handler that missed the id."
tags: ["dbmi-cdc", "error", "405", "415", "500"]
x-idmc-id: "L-DBMI-002"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read the `-ing` host's answers: a typed error is a live handler, `No static resource` is an absent route

`GET https://<pod>-ing.<domain>.informaticacloud.com/dbmi/public/api/v2/task/details` with a bogus id returns `{errorCode:404, errorMessage:'DBMI_TASK_WAS_NOT_FOUND'}`: a live handler that missed the id. `No static resource <path>` means the route is absent on that host. `GET .../task/create` returns 405 (the POST exists), and an empty `POST` returns 500 `Cannot invoke "Object.getClass()" because "o" is null` (the handler parsed and ran). `GET .../dbmi/public/api/v2/job/status` returned 415 `Content-Type is not supported` with and without parameters; read status from `GET /dbmi/api/v1/task/<taskId>/job` instead.

# Evidence

live probes 2026-07-26; one 2026-09-22 run reports job/status answering a GET that carried a JSON body {"jobId":<n>} (not re-verified)[^evidence]

[^evidence]: Field evidence
