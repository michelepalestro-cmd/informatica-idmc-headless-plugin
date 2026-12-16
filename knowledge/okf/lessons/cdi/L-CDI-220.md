---
type: "IDMC Lesson"
title: "Event-driven pickup from SharePoint Online for a mapping task: a Graph change-feed poll triggers the job, the task's own pre-processing step downloads only new files"
description: "For 'drop a document in SharePoint and IDMC processes it' without a schedule: a small service on the Secure Agent host polls Microsoft Graph delta on the document library (GET /drives/<id>/root/delta, one call every few…"
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-220"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Event-driven pickup from SharePoint Online for a mapping task: a Graph change-feed poll triggers the job, the task's own pre-processing step downloads only new files

For 'drop a document in SharePoint and IDMC processes it' without a schedule: a small service on the Secure Agent host polls Microsoft Graph delta on the document library (GET /drives/<id>/root/delta, one call every few seconds; start with token=latest). When a file changes it waits until uploads go quiet for a few seconds (so a multi-file drop becomes one run) and starts the mapping task with POST /api/v2/job. The download itself happens inside the task: its preProcessingCmd pulls every file whose item id + cTag is not yet in a local ledger into the folder the flat-file connection reads, so the Run button behaves the same as an upload. No upload means no job and no warehouse wake-up. Guard it: one run at a time (check activityMonitor), runs per hour/day, the same file version at most twice, back-off after a failed run, a pause file.

# Evidence

One live build on a Linux Secure Agent: upload seen in 4 s, job started 18 s later, run 101 s; six demo uploads verified end to end (30 of 30 checks); offline tests of the watcher logic (17 cases).[^evidence]

[^evidence]: Field evidence
