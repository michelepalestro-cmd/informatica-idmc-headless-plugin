---
type: "IDMC Lesson"
title: "Content Publish Task jobs show PARTIAL_COMPLETED before COMPLETED and are purged from the job list within minutes"
description: "Right after a glossary write, its Content Publish Task (one child, 'Commit Task') can read PARTIAL_COMPLETED; about two minutes later the Commit Task runs again and the job turns COMPLETED."
tags: ["cdgc", "gotcha", "500"]
x-idmc-id: "L-CDGC-175"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Content Publish Task jobs show PARTIAL_COMPLETED before COMPLETED and are purged from the job list within minutes

Right after a glossary write, its Content Publish Task (one child, 'Commit Task') can read PARTIAL_COMPLETED; about two minutes later the Commit Task runs again and the job turns COMPLETED. One job's Commit Task stayed RUNNING for more than 20 minutes while its term was already Published and searchable. Completed Content Publish Tasks then drop out of `GET .../data360/observable/api/v1/jobs` (the list reports `partialResult` true and its total shrinks), and the single-job route `observable/v1/jobs/<jobId>` answers 500 for them, within about 20 minutes. Judge a glossary write by reading the assets back (`core.assetLifecycle` Published), not by the job status; keep these jobs out of failure alerts; and count them for a job budget at write time (one per create, PATCH or publish call), because a later read of the job list under-counts.

# Evidence

25 publish jobs from one load of 25 creates: 15 COMPLETED, 9 PARTIAL_COMPLETED and 1 RUNNING on the first read, 23 COMPLETED and 1 RUNNING two minutes later; 20 minutes later only the running one was still listed and by-id reads of the others returned 500; all 24 terms and the domain Published[^evidence]

[^evidence]: Field evidence
