---
type: "IDMC Lesson"
title: "There is no DBMI update verb: re-import an edited export, or create a new task and delete the old one"
description: "Option A: stop and undeploy the job (an import is refused while the task is deployed), v3-export the task, edit `<name>.DBMI_TASK.dat` (for example `common.runtimeSettings.runtimePropsMap` or `datatypeChangeRules`), rep…"
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-007"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# There is no DBMI update verb: re-import an edited export, or create a new task and delete the old one

Option A: stop and undeploy the job (an import is refused while the task is deployed), v3-export the task, edit `<name>.DBMI_TASK.dat` (for example `common.runtimeSettings.runtimePropsMap` or `datatypeChangeRules`), replace that file's SHA-256 line in `exportPackage.chksum`, import with OVERWRITE, then deploy and start again (a new job id). Option B: read the task with `task/details`, edit `documents[].dbmiTask`, `POST task/create` a new task, deploy it, and delete the old one with `DELETE https://<pod>.<domain>.informaticacloud.com/frs/api/v1/BaseEntities('<frsId>')` (header `IDS-SESSION-ID`). Option B is also the quickest way to clone a working task.

# Evidence

a FlushPeriod change took effect through option A (2026-09-26); an imported task that would not deploy was replaced through option B (2026-09-28)[^evidence]

[^evidence]: Field evidence
