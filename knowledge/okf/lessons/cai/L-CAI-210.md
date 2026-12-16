---
type: "IDMC Lesson"
title: "tf/status list mode: runStatus/startTime/endTime/offset/rowLimit (default 10, max 50) and subtaskDetails=Yes"
description: "Besides `GET <pod root>/active-bpel/services/tf/status/<runId>`, the vendor docs give a list form `GET .../active-bpel/services/tf/status?runStatus=Success|Failed|Suspended|Running&startTime=<UTC ISO>&endTime=<UTC ISO>&…"
tags: ["cai", "route"]
x-idmc-id: "L-CAI-210"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# tf/status list mode: runStatus/startTime/endTime/offset/rowLimit (default 10, max 50) and subtaskDetails=Yes

Besides `GET <pod root>/active-bpel/services/tf/status/<runId>`, the vendor docs give a list form `GET .../active-bpel/services/tf/status?runStatus=Success|Failed|Suspended|Running&startTime=<UTC ISO>&endTime=<UTC ISO>&offset=<n>&rowLimit=<n>` (query names are case-sensitive; rowLimit defaults to 10 rows and caps at 50, so page with offset). Add `?subtaskDetails=Yes` to get subtaskDetails.details.tasks[] for each child step (default No returns an empty list). Needs the privilege to view job results in Monitor. The sample response serialises the 19-digit runId as a JSON number (1.1242464044289925e+18): parse it as a big integer or string, never a float, or the id you poll or terminate with will be wrong. Refines [L-CAI-168](../cai/L-CAI-168.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
