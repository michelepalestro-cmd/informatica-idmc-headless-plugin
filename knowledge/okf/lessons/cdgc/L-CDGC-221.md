---
type: "IDMC Lesson"
title: "Cancel a running or stuck catalog job: POST ccgf-orchestration-management-api-server jobs/<jobId>/operations/cancel"
description: "The Cancel Job button on Metadata Command Center > Monitor > <job> sends `POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-orchestration-management-api-server/api/v1/jobs/<jobId>/operations/cancel` (200)."
tags: ["cdgc", "overturned", "406"]
x-idmc-id: "L-CDGC-221"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cancel a running or stuck catalog job: POST ccgf-orchestration-management-api-server jobs/<jobId>/operations/cancel

The Cancel Job button on Metadata Command Center > Monitor > <job> sends `POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-orchestration-management-api-server/api/v1/jobs/<jobId>/operations/cancel` (200). The job shows CANCEL REQUESTED at once and CANCELLED about two minutes later, which releases the source lock, so the next scan run is accepted instead of 406 'Job is in progress'. Get the job id from `GET .../data360/observable/api/v1/jobs?limit=N` ([L-CDGC-037](../cdgc/L-CDGC-037.md)): the stuck one is the source's sync job still RUNNING. A catalog job can sit in a RUNNING task (for example Test Connection) long after its client gave up; cancel it before re-running. The call was captured from the console; a direct script replay with the identity headers is not yet recorded. Newer evidence: [L-CDGC-225](../cdgc/L-CDGC-225.md).

# Evidence

a Tableau source sync stuck 74 min in Test Connection: Cancel Job -> captured POST .../jobs/<id>/operations/cancel 200 -> CANCELLED in ~2 min; the next connection test passed (2026-10-26)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-040](../cdgc/L-CDGC-040.md)
