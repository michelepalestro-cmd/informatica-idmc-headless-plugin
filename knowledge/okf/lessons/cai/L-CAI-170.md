---
type: "IDMC Lesson"
title: "Bulk-terminate taskflow runs: PUT /active-bpel/services/tf/terminate {\"runid\":[...]}, up to 200 per call"
description: "`PUT https://<pod>.<domain>.informaticacloud.com/active-bpel/services/tf/terminate` with body `{\"runid\": [\"<tfRunId>\", ...]}` (at most 200 string ids) kills the runs."
tags: ["cai", "route"]
x-idmc-id: "L-CAI-170"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bulk-terminate taskflow runs: PUT /active-bpel/services/tf/terminate {"runid":[...]}, up to 200 per call

`PUT https://<pod>.<domain>.informaticacloud.com/active-bpel/services/tf/terminate` with body `{"runid": ["<tfRunId>", ...]}` (at most 200 string ids) kills the runs. It cannot be undone: a terminated run cannot be resumed, only re-run. The caller's user or group must be in each taskflow's Allowed Users/Groups (Start step properties, then republish), or the call answers 403. A good preview step resolves each id through tf/status, so the name and state are shown before confirming.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
