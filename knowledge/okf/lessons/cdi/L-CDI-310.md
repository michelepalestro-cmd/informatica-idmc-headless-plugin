---
type: "IDMC Lesson"
title: "Bridge a mapping-task run to its parent taskflow: parentTaskFederatedId plus POST /public/core/v3/lookup"
description: "Each v2 activityLog entry carries `parentTaskFederatedId`, a v3 federated id."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-310"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bridge a mapping-task run to its parent taskflow: parentTaskFederatedId plus POST /public/core/v3/lookup

Each v2 activityLog entry carries `parentTaskFederatedId`, a v3 federated id. `POST <baseApiUrl>/public/core/v3/lookup` with `{"objects":[{"id":"<parentTaskFederatedId>"}]}` returns the parent TASKFLOW's path, name and type (`objects[0].path`). With this, a failure alert can name the taskflow, and the name feeds the /active-bpel/rt re-run. Lookup failures should never block the alert.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
