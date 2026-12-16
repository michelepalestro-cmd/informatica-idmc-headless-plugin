---
type: "IDMC Lesson"
title: "Stop anything running: job/stop with cleanStop for tasks, restadmin terminate for taskflows; the set of non-terminal states"
description: "The CLI treats these states as running: AWAITING_AUTO_RESTART, CHILD_SUSPENDED, INITIALIZED, NOT_STARTED, QUEUED, RUNNING, SKIPPED, SUBMITTED, SUSPENDED, TRYING_TO_STOP."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-307"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Stop anything running: job/stop with cleanStop for tasks, restadmin terminate for taskflows; the set of non-terminal states

The CLI treats these states as running: AWAITING_AUTO_RESTART, CHILD_SUSPENDED, INITIALIZED, NOT_STARTED, QUEUED, RUNNING, SKIPPED, SUBMITTED, SUSPENDED, TRYING_TO_STOP. A task is stopped with `POST /saas/api/v2/job/stop?cleanStop=true` and `{"@type":"job","taskFederatedId":"<assetId>","taskType":"<assetType>"}`. A taskflow is stopped with `PUT https://<pod>.<domain>.informaticacloud.com/active-bpel/restadmin/processes/<pid>/terminate?isManual=true` using the cookie and XSRF auth, with `<pid>` from the JobLogEntries `extraData`. The KB knows only the bare documented terminate PUT and has nothing on `cleanStop`. Refines [L-CAI-044](../cai/L-CAI-044.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
