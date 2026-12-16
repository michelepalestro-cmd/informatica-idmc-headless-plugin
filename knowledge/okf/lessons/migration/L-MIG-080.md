---
type: "IDMC Lesson"
title: "FRS rename refuses parentheses in the NEW name (FRS_082), even when the old name has them; a rename also updates linear taskflows"
description: "`PATCH .../frs/api/v1/Documents('<id>')` with a name containing '(' or ')' answers 400 FRS_082 \"Name '<n>' is not valid because it contains the following characters: '()'\" and changes nothing (the description in the sam…"
tags: ["migration", "gotcha", "400", "FRS_082"]
x-idmc-id: "L-MIG-080"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# FRS rename refuses parentheses in the NEW name (FRS_082), even when the old name has them; a rename also updates linear taskflows

`PATCH .../frs/api/v1/Documents('<id>')` with a name containing '(' or ')' answers 400 FRS_082 "Name '<n>' is not valid because it contains the following characters: '()'" and changes nothing (the description in the same body is not applied either), although objects created by import can carry parentheses. Drop them from the new name and resend. A rename of a mapping task through FRS also shows at once in every v2 linear taskflow that runs it (`GET /api/v2/workflow/<id>` tasks[].name), because the taskflow binds by taskId; the taskflow, the tasks' mapping, runtime and pre/post commands were unchanged and a run after the rename succeeded with the same row counts. Activity-log entries keep the name the object had at run time, so scripts that match runs by name must accept both names.

# Evidence

71 objects renamed or re-described in one org (mappings, mapping tasks, linear taskflows, rule specifications, CLAIRE models, folders, project): all 204 + read-back; one 400 FRS_082 for a name with '(5 digits)'; two taskflow runs green after the rename[^evidence]

[^evidence]: Field evidence
