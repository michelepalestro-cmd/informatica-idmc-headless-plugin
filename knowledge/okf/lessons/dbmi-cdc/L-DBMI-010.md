---
type: "IDMC Lesson"
title: "DBMI tasks are not v2 tasks: `/api/v2/job` gives UI_13404 and `/api/v2/mttask` gives REPO_19035"
description: "`POST /saas/api/v2/job` with a DBMI task id returns 403 `UI_13404 'Object identifier is not valid or missing'` for every taskType tried (MI_TASK, DMI, DBMI, DRS, MTT), and so does the agent's runAJob utility."
tags: ["dbmi-cdc", "error", "403", "REPO_19035", "UI_13404"]
x-idmc-id: "L-DBMI-010"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DBMI tasks are not v2 tasks: `/api/v2/job` gives UI_13404 and `/api/v2/mttask` gives REPO_19035

`POST /saas/api/v2/job` with a DBMI task id returns 403 `UI_13404 'Object identifier is not valid or missing'` for every taskType tried (MI_TASK, DMI, DBMI, DRS, MTT), and so does the agent's runAJob utility. `GET /saas/api/v2/mttask/<id>` on a DBMI id returns 403 `REPO_19035`. No managed MCP tool deploys a DBMI task. Use the `-ing` plane.

# Evidence

five taskType variants all 403 UI_13404 and 403 REPO_19035 (2026-09-22); full managed MCP registry enumeration (2026-09-23)[^evidence]

[^evidence]: Field evidence
