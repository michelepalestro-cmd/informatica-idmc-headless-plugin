---
type: "IDMC Lesson"
title: "Under the IDMC scheduler, 'User does not have permission to execute the asset referenced by the transformation' means the DQ mapping task was never started over the API since its import"
description: "Signature: a linear taskflow started by an IDMC schedule (activity log runContextType SCHEDULER) fails each mapping task that uses a Data Quality asset in 2-4 s, before it reaches the agent (no agentId, no session log),…"
tags: ["cdi", "error"]
x-idmc-id: "L-CDI-338"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-12-21"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-21"}]
stale_after: "2027-04-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Under the IDMC scheduler, 'User does not have permission to execute the asset referenced by the transformation' means the DQ mapping task was never started over the API since its import

Signature: a linear taskflow started by an IDMC schedule (activity log runContextType SCHEDULER) fails each mapping task that uses a Data Quality asset in 2-4 s, before it reaches the agent (no agentId, no session log), with 'Failed to create the following transformation: <name> (RuleSpecification|DQAsset) - User does not have permission to execute the asset referenced by the transformation <name>'. Tasks without DQ assets in the same run succeed. Cause: the mapping task has not been started over the REST API (POST /api/v2/job, runContextType REST_API_V2) since it was imported; until then the scheduler cannot create its DQ transformations. Not the cause (all checked live): the run-as user (startedBy is the same user for scheduled and API runs), object permissions (GET /saas/public/core/v3/objects/<id>/permissions returns [] and .../permissions/checkAccess says execute=true for the asset, mapping and folder), concurrency (the first task of a run fails alone), the taskflow wrapper (an API-started one-task taskflow passes), the asset content (a passing older task references the same objects), and a GET of the task or mapping (does not help). Fix: after every import of mapping tasks with DQ assets, start each task once over the API, wait until the activity monitor shows it RUNNING on the agent, then stop it (POST /api/v2/job/stop): about 20-25 s a task; the database cancelled the stopped source query and an aggregating target wrote nothing. Starting the whole taskflow once over the API (POST /api/v2/job taskType WORKFLOW) also warms every task in it, at the cost of a full run. A pass from a task-level schedule did not warm the task for the taskflow. Verify: bind a one-off schedule (v2 schedule interval 'None') to a one-task taskflow holding the task, plus a never-started control task in a second taskflow on the same schedule: the warmed task passes, the control fails with the message. Refines [L-CDI-287](../cdi/L-CDI-287.md) (the message is indeed not retryable, but the fix is the API warm-up start, not a permission or role change).

# Evidence

proven 2026-12-21: one-off schedule run of a one-task taskflow failed; one API start of the task; the same one-off schedule passed (about 7 million source rows) while two never-started control tasks failed in the same minute; an API start stopped after 22 s then let a third task pass under the scheduler (about 11 million source rows); 147 DQ task attempts tabulated from the activity log fit the rule except one task-level-schedule pass[^evidence]

[^evidence]: Field evidence
