---
type: "IDMC Lesson"
title: "Run connectionAssignment MERGE and SPLIT jobs one at a time: overlapping jobs on one reference both report FAILED"
description: "Each `POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-contentv2/api/v1/assignment/connectionAssignment?operationType=MERGE` (or `SPLIT`) job took about 5 minutes."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-210"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Run connectionAssignment MERGE and SPLIT jobs one at a time: overlapping jobs on one reference both report FAILED

Each `POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-contentv2/api/v1/assignment/connectionAssignment?operationType=MERGE` (or `SPLIT`) job took about 5 minutes. When a SPLIT on a connection reference was started while a MERGE on the same reference was still running, both jobs ended FAILED ('Merge/Split Operation FAILED', with no error text in the job's `outputProperties`), although the MERGE's Bulk Ingestion step had completed and its lineage edges appeared. So a FAILED assignment job does not tell you what was written: read the lineage back. Start one assignment job, poll `GET https://idmc-api.<domain>.informaticacloud.com/data360/observable/v1/jobs/<jobId>?expandChildren=TASK-HIERARCHY` until it is COMPLETED, then start the next; re-run that way, all three jobs COMPLETED. Budget about 5 minutes per job when you move references from one catalog source to another.

# Evidence

a SPLIT started on a reference while its MERGE was running: both jobs FAILED with no error text in outputProperties, yet the MERGE's Bulk Ingestion step COMPLETED and its edges were read back; the same three jobs re-run one at a time all COMPLETED, about 5 minutes each (2026-10-19)[^evidence]

[^evidence]: Field evidence
