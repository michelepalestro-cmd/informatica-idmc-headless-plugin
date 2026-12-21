---
type: "IDMC Lesson"
title: "Delete a schedule; a deleted schedule's GET returns an empty 200 shell"
description: "`DELETE /api/v2/schedule/<id>` → 200."
tags: ["cdi", "route", "REPO_52013"]
x-idmc-id: "L-CDI-081"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete a schedule; a deleted schedule's GET returns an empty 200 shell

`DELETE /api/v2/schedule/<id>` → 200. A GET of the deleted schedule returns an empty 200 shell, so confirm with `GET /api/v2/schedule` (the list). Unbind or delete schedules before deleting the tasks bound to them (`REPO_52013`).

# Evidence

read-backs during a cleanup[^evidence]

[^evidence]: Field evidence
