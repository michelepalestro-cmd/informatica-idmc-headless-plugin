---
type: "IDMC Lesson"
title: "Start a task by path: v3 lookup id works as taskFederatedId in POST /api/v2/job; the job body also takes callbackURL and runtime parameter-file fields"
description: "The CLI resolves `<project>/<folder>/<task>` with `POST /public/core/v3/lookup` and sends the returned v3 id as `taskFederatedId` in `POST /saas/api/v2/job` with `{\"@type\":\"job\",\"taskFederatedId\":\"<v3 id>\",\"taskType\":\"M…"
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-308"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Start a task by path: v3 lookup id works as taskFederatedId in POST /api/v2/job; the job body also takes callbackURL and runtime parameter-file fields

The CLI resolves `<project>/<folder>/<task>` with `POST /public/core/v3/lookup` and sends the returned v3 id as `taskFederatedId` in `POST /saas/api/v2/job` with `{"@type":"job","taskFederatedId":"<v3 id>","taskType":"MTT"}`, plus optional `callbackURL` and `runtime:{parameterFileName:"<file>",parameterFileDir:"<dir>"}` to override the parameter file per run. This matches the KB's finding that taskFederatedId works only with the task's own federated id in the same org: the v3 object id is that id. Refines [L-CDI-057](../cdi/L-CDI-057.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
