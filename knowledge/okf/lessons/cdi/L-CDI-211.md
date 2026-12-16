---
type: "IDMC Lesson"
title: "Download a task run's session log over REST: GET /api/v2/activity/activityLog/<entryId>/sessionLog"
description: "`GET <serverUrl>/api/v2/activity/activityLog/<entryId>/sessionLog` with header `icSessionId: <v2 session>` and `Accept: */*` returns the run's session log as plain text (about 75 KB for a 5-target mapping), so run evide…"
tags: ["cdi", "route", "OPT_63367", "OPT_63375", "TM_6721", "TM_6722"]
x-idmc-id: "L-CDI-211"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Download a task run's session log over REST: GET /api/v2/activity/activityLog/<entryId>/sessionLog

`GET <serverUrl>/api/v2/activity/activityLog/<entryId>/sessionLog` with header `icSessionId: <v2 session>` and `Accept: */*` returns the run's session log as plain text (about 75 KB for a 5-target mapping), so run evidence can be read without a shell on the agent host (the on-disk logs of [L-CDI-064](../cdi/L-CDI-064.md)). `<entryId>` is the `id` of the run's activity-log entry, not its `runId`. Grep the text for what you must prove: `TM_6721`/`TM_6722` (optimization start and finish with its duration), `OPT_63367` (full SQL ELT enabled, [L-CDI-202](../cdi/L-CDI-202.md)), `OPT_63375` (the fallback mode), the connector's `INSERT INTO` lines and per-step execution times, or the first `[ERROR]` of a failed run ([L-CDI-210](../cdi/L-CDI-210.md)). Save the text with the run id as evidence: it is the only proof of what the engine actually did.

# Evidence

HTTP 200 for two runs (76,677 and 76,524 characters, one pushdown and one agent-mode run of the same mapping); used to prove pushdown[^evidence]

[^evidence]: Field evidence
