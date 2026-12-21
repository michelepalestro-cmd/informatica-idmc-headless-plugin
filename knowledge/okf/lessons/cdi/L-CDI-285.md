---
type: "IDMC Lesson"
title: "Per-run SQL longer than about 4,000 characters: put it in a per-task parameter file on the agent, not in the in-out parameter default (REPO_19001)"
description: "An in-out parameter whose default value is a long SQL statement (about 4K characters and up) makes `POST /api/v2/mttask` fail 403 `REPO_19001` 'An error occurred while saving the Mapping task to the repository.' Working…"
tags: ["cdi", "recipe", "403", "REPO_19001", "VAR_27062"]
x-idmc-id: "L-CDI-285"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Per-run SQL longer than about 4,000 characters: put it in a per-task parameter file on the agent, not in the in-out parameter default (REPO_19001)

An in-out parameter whose default value is a long SQL statement (about 4K characters and up) makes `POST /api/v2/mttask` fail 403 `REPO_19001` 'An error occurred while saving the Mapping task to the repository.' Working pattern: the mapping's Source query is the in-out parameter `$$SRC_SQL`; the task sets `parameterFileName` = '<lane>.param', which the agent resolves in `<agent_home>/apps/Data_Integration_Server/data/userparameters/`; the file holds one line `$$SRC_SQL=<the SQL on one line>`. Before each run, install that run's staged file on the agent host (this needs a shell on the host) and fail the item if the install fails, so a lane never reruns the previous SQL. For N lanes, clone the task N times: GET /api/v2/mttask/<base>, drop id, frsGuid, create/update stamps, lastRunTime, orgId, scheduleId and federatedId, pop `parameters[].id`, set a new name and parameterFileName, POST. Start with POST /api/v2/job {taskId, taskType MTT} and poll the activity log by runId. The agent also writes its own `data/parameters/s_mtt_<taskId>.param`; the session-log warning VAR_27062 'Cannot find section for worklet' about it is harmless. When a mapping that already has tasks gains a new in-out parameter, an OVERWRITE import fails while deploying the change to the dependent tasks: delete the task, import, then recreate it ([L-CDI-271](../cdi/L-CDI-271.md)).

# Evidence

Two REPO_19001 task saves; 12 cloned lanes then ran hundreds of capture items, each with its own staged parameter file; task delete-import-recreate after the parameter was added (2026-11-01)[^evidence]

[^evidence]: Field evidence
