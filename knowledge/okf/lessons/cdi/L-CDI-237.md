---
type: "IDMC Lesson"
title: "Finding your tasks: the v2 mttask list has no frsGuid and its 'valid' is always false; a v3 type query stops at 200"
description: "`GET /api/v2/mttask` lists every task but without `frsGuid`, and its `valid` field read false for every task, also ones that run (the per-task `GET /api/v2/mttask/<id>` says valid true)."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-237"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Finding your tasks: the v2 mttask list has no frsGuid and its 'valid' is always false; a v3 type query stops at 200

`GET /api/v2/mttask` lists every task but without `frsGuid`, and its `valid` field read false for every task, also ones that run (the per-task `GET /api/v2/mttask/<id>` says valid true). `GET /public/core/v3/objects?q=type=='MTT'&limit=200` returned only the first 200 of an org's 260 tasks, so new tasks were missing from it. Match tasks by a name convention (for example a project prefix) or query by location (`q=location=='<Project>/<Folder>'`), and read validity per task. A new v2 linear taskflow (`POST /api/v2/workflow`) is created in Default and its v2 read has no frsGuid either: find it with `q=location=='Default'` by name and move it with FRS MoveEntities.

# Evidence

list valid=false for 260 tasks incl. running ones; per-task GET valid=true; v3 type query 200 of 260; taskflow found in Default by name and moved (FRS_200)[^evidence]

[^evidence]: Field evidence
