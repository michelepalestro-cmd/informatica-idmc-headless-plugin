---
type: "IDMC Lesson"
title: "Poll a File Ingestion run over REST, and drive copy-then-mapping from a CAI process: POST mftsaas/api/v1/job, then GET job/<runId>/status"
description: "`POST https://<pod>.<domain>.informaticacloud.com/mftsaas/api/v1/job` with `{\"taskId\": \"<File Ingestion task id>\"}` and both headers `IDS-SESSION-ID` and `INFA-SESSION-ID` (the v2 session id) starts the task and returns…"
tags: ["dbmi-cdc", "route"]
x-idmc-id: "L-DBMI-061"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Poll a File Ingestion run over REST, and drive copy-then-mapping from a CAI process: POST mftsaas/api/v1/job, then GET job/<runId>/status

`POST https://<pod>.<domain>.informaticacloud.com/mftsaas/api/v1/job` with `{"taskId": "<File Ingestion task id>"}` and both headers `IDS-SESSION-ID` and `INFA-SESSION-ID` (the v2 session id) starts the task and returns `runId`. `GET .../mftsaas/api/v1/job/<runId>/status` returns `jobStatus` and `successFiles`. While jobStatus is empty, SUBMITTED, QUEUED, STARTING or RUNNING, wait and poll again; a 2-file copy reached SUCCESS in under 20 s. The host is the pod host without `/saas` (the `/saas/mftsaas/api/v1/` form returned the login page, [L-AUTH-007](../auth/L-AUTH-007.md)). From a CAI service connector, the sequence is: IDMC login action, start, then a Wait + Jump poll loop (8 s, capped at 30 polls). Start the mapping's taskflow only when jobStatus is SUCCESS, so a process copies files with the native connector and then parses them (same pattern as [L-CAI-153](../cai/L-CAI-153.md)). A task started this way has no used-by link from the process. A cleanup that moved it to an archive folder as 'unused' broke the live flow. Grep the CAI process XML for task ids before you archive anything ([L-CLEAN-025](../org-cleanup/L-CLEAN-025.md)).

# Evidence

4 runs started and polled from a CAI process, each SUCCESS with 2 files, each followed by a green taskflow (2026-10-26)[^evidence]

[^evidence]: Field evidence
