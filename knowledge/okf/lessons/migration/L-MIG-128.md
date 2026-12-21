---
type: "IDMC Lesson"
title: "Carry task runtime state (sequence NEXTVAL, last run time) across orgs with fetchState/loadState"
description: "v3 export/import moves definitions but not run state, so a migrated mapping task's Sequence Generator restarts at 0."
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-128"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Carry task runtime state (sequence NEXTVAL, last run time) across orgs with fetchState/loadState

v3 export/import moves definitions but not run state, so a migrated mapping task's Sequence Generator restarts at 0. Source org: `POST <baseApiUrl>/public/core/v3/fetchState` {name, objects:[{id:<project|folder|asset id>}]} (no more than 1000 objects), poll `GET .../fetchState/<jobId>[?expand=objects]` until SUCCESSFUL, download `GET .../fetchState/<jobId>/package` (ZIP of `<task>.<type>.runtime.json` files: taskRun.lastRuntime and taskStateVariables[{category TX_VARIABLE, name, value}]). Target org: `POST .../loadState/package` multipart part `package`, then `POST .../loadState/<loadJobId>` {name, importSpecification:{includeObjects:[ids], objectSpecification:[{sourceObjectId, targetObjectId}]}}, poll `GET .../loadState/<id>?expand=objects`. Only lastRuntime and (mapping tasks) state values may be edited in the files. Limit: 100 fetchState and 100 loadState calls per org per day.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
