---
type: "IDMC Lesson"
title: "Resolve DBMI numeric ids by name: task/fetchId (task id, also a paged task list) and task/fetch/<taskId>/job (job id)"
description: "On `https://<pod>-ing.<domain>.informaticacloud.com` with IDS-SESSION-ID: `GET /dbmi/public/api/v2/task/fetchId?taskName=<name>&projectId=<frsProjectId>&folderId=<frsFolderId>` returns the integer taskId for an existing…"
tags: ["dbmi-cdc", "route", "404"]
x-idmc-id: "L-DBMI-069"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Resolve DBMI numeric ids by name: task/fetchId (task id, also a paged task list) and task/fetch/<taskId>/job (job id)

On `https://<pod>-ing.<domain>.informaticacloud.com` with IDS-SESSION-ID: `GET /dbmi/public/api/v2/task/fetchId?taskName=<name>&projectId=<frsProjectId>&folderId=<frsFolderId>` returns the integer taskId for an existing database/application ingestion task (project and folder ids come from `GET /frs/api/v1/Documents?$filter=name eq '<task>'` or the Explore URL). Without a name it lists tasks: `?orderBy=name|createdTime|lastUpdatedTime|lastAccessedTime&pageNo=<n>&pageSize=<n>`. After deploy, `GET /dbmi/public/api/v2/task/fetch/<taskId>/job` returns the jobId (plus assetName etc.) that job/start, stop, resume, status and metrics need. Deploy itself (`POST .../task/deploy/<taskId>`) answers 202 {jobId, deploymentStatus:"processing_deploy"} and runs asynchronously; 404 means the task id is unknown. Refines [L-DBMI-003](../dbmi-cdc/L-DBMI-003.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
