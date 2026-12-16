---
type: "IDMC Lesson"
title: "UI_13404, UI_13429 and REPO_19035 on job start: wrong object type, stale id or another org"
description: "- `POST /api/v2/job` with a Database Ingestion or Mass Ingestion task, a profile, or an undeployed object gives `403 UI_13404` \"Object identifier is not valid or missing\" for every `taskType`."
tags: ["cdi", "error", "403", "REPO_19035", "UI_13404", "UI_13429"]
x-idmc-id: "L-CDI-058"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# UI_13404, UI_13429 and REPO_19035 on job start: wrong object type, stale id or another org

- `POST /api/v2/job` with a Database Ingestion or Mass Ingestion task, a profile, or an undeployed object gives `403 UI_13404` "Object identifier is not valid or missing" for every `taskType`. Run those through their own services. - A federated id that no longer resolves gives `403 UI_13429`. - `GET /api/v2/mttask/<id>` on an id that is not a mapping task, or that belongs to another org, gives `403 REPO_19035` "task does not exist".

# Evidence

the recorded 403 answers for 5 taskType variants and several object types[^evidence]

[^evidence]: Field evidence
