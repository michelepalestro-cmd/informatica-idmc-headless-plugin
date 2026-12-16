---
type: "IDMC Lesson"
title: "Retry a FAILED IDMC task once on transient error signatures only, never on the job-cap error, and classify SaaS-target WARNINGs separately"
description: "When an external orchestrator or watcher starts mapping tasks or taskflows (`POST /api/v2/job`, watched through the activity log), classify a FAILED task's error text and start it once more (after about 20 s, or at once…"
tags: ["cdi", "recipe", "404", "409", "503", "504", "HTTP 500"]
x-idmc-id: "L-CDI-205"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Retry a FAILED IDMC task once on transient error signatures only, never on the job-cap error, and classify SaaS-target WARNINGs separately

When an external orchestrator or watcher starts mapping tasks or taskflows (`POST /api/v2/job`, watched through the activity log), classify a FAILED task's error text and start it once more (after about 20 s, or at once for a lane's critical-path task) only if it matches a transient pattern: 'Retrying may solve the problem' (a BigQuery 503 backend error), HTTP 500/502/503/504 in the message, 'backend error', 'service unavailable', 'rate limit', 'connection reset', a staging-file upload error, "Table [<table>] does not exist" for a table that does exist, and `Temp_View<digits>` with 409 or 404 (concurrent BigQuery query-source collisions, [L-CDI-160](../cdi/L-CDI-160.md)). Never retry 'monthly limit' (the job-cap error, [L-IPU-041](../ipu-licensing/L-IPU-041.md)): hand it to the quota breaker ([L-CDI-132](../cdi/L-CDI-132.md)). Report every other failure (heap OOM, validation, authentication, data errors) without retrying, and do not auto-retry SaaS writes that failed on target-side limits such as a full CRM (they only repeat, [L-CAI-080](../cai/L-CAI-080.md)). Retry only once: record the first error and a RETRYING state so the retry shows in run history, keep a state file of runs already re-run so a second failure is never retried, and count each retry as one more job against the monthly cap. A persistent 'Internal error ... DTM process terminated unexpectedly' is a host problem ([L-AGENT-063](../agent/L-AGENT-063.md)); after a staging 5001 check the target row count first ([L-CDI-130](../cdi/L-CDI-130.md)). Keep the watcher's own network errors (DNS, timeouts) from triggering any IDMC call, and stop it at once on a rejected login instead of looping ([L-AUTH-042](../auth/L-AUTH-042.md)). Without a retry an event-driven lane leaves the triggering record waiting for the next event: one transient 'does not exist' failure on the golden-record mapping cost a record 28 minutes. Treat WARNING per task, not per lane: a WARNING with rejected rows on a SaaS target (storage full, duplicates, locks) is a target problem to alert on, not a pipeline failure, while a WARNING that wrote 0 rows is a failure ([L-CDI-060](../cdi/L-CDI-060.md)); an orchestrator that failed whole lanes on any WARNING marked lanes FAILED although the golden records and marts had landed.

# Evidence

24 h census of one org (711 top-level entries: 612 SUCCESS, 97 WARNING, 2 FAILED): both failures were transient cloud errors (a BigQuery 503 and a staging-file upload error) and the next run of each succeeded; all 97 WARNINGs were SaaS upserts rejected with STORAGE_LIMIT_EXCEEDED; a golden-record mapping failed 1 in 52 runs with 'Table [...] does not exist' on an existing table (2026-10-01); a scheduled taskflow's single re-run after a BigQuery 503 succeeded (2026-09-29); the overall recovery rate of the retry was not recorded[^evidence]

[^evidence]: Field evidence
