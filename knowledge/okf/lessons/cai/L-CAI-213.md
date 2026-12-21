---
type: "IDMC Lesson"
title: "tf/status pollers: 200 {\"status\":\"No status available.\"} means purged logs (not running); 503 needs at least 6 retries from 10 s"
description: "`GET <pod root>/active-bpel/services/tf/status/<runId>` is served by the job log service."
tags: ["cai", "gotcha", "400", "503", "CMN_003", "HTTP 200", "JLS_007"]
x-idmc-id: "L-CAI-213"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# tf/status pollers: 200 {"status":"No status available."} means purged logs (not running); 503 needs at least 6 retries from 10 s

`GET <pod root>/active-bpel/services/tf/status/<runId>` is served by the job log service. Purged run logs answer HTTP 200 with {"status":"No status available."}, so a poller that treats every non-terminal status as still running (terminal set SUCCESS, FAILED, SUSPENDED) loops until its timeout: treat that string as 'unknown, stop'. An unknown run id answers 400 CMN_003 (property not defined in JobLogEntry) and a bad filter 400 JLS_007. When JLS is down it answers 503 '503-Service Unavailable.'; the vendor recommends at least six retries with exponential backoff starting at 10 s (one orchestrator caps at 300 s). Subtask rows under subtaskDetails carry status QUEUED, STARTING, RUNNING, COMPLETED, ... plus rowsProcessed, successRows, errorRows. Refines [L-CAI-168](../cai/L-CAI-168.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
