---
type: "IDMC Lesson"
title: "Advanced taskflow run status: GET /active-bpel/services/tf/status/<runId> on the pod host root"
description: "`GET https://<pod>.<domain>.informaticacloud.com/active-bpel/services/tf/status/<tfRunId>` (the login baseApiUrl with `/saas` stripped; the client sends the session as INFA-SESSION-ID, icSessionId and IDS-SESSION-ID) re…"
tags: ["cai", "route"]
x-idmc-id: "L-CAI-168"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Advanced taskflow run status: GET /active-bpel/services/tf/status/<runId> on the pod host root

`GET https://<pod>.<domain>.informaticacloud.com/active-bpel/services/tf/status/<tfRunId>` (the login baseApiUrl with `/saas` stripped; the client sends the session as INFA-SESSION-ID, icSessionId and IDS-SESSION-ID) returns `status` (RUNNING, SUSPENDED, FAILED, ...), `assetName`, duration and `startedBy`. The taskflow runId is a large numeric id (about 19 digits), not the v2 activityMonitor runId. Published taskflow runs are absent from v2 activityMonitor and activityLog, and the author found no API that lists these runIds: they came from the Monitor UI. Rule: if a call 404s, toggle the /saas prefix first. Refines [L-CAI-041](../cai/L-CAI-041.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
