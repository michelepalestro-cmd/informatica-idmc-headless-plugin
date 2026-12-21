---
type: "IDMC Lesson"
title: "No REST cancel for a running scan, and a stuck job locks the source"
description: "Every cancel variant tried returned 404 or 405, including `POST .../data360/executable/v1/catalogsource/<id>/cancel` (404)."
tags: ["cdgc", "wall", "400", "404", "406"]
x-idmc-id: "L-CDGC-040"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
status: "deprecated"
superseded_by: "/lessons/cdgc/L-CDGC-221.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# No REST cancel for a running scan, and a stuck job locks the source

Every cancel variant tried returned 404 or 405, including `POST .../data360/executable/v1/catalogsource/<id>/cancel` (404). Cancel in MCC (Catalog Sources or Monitor). While a stuck job holds the source's lock, every run returns 406 and a delete returns 400 "Job is in progress ... cancel current job", so automation that loops "run until accepted" never succeeds.

# Evidence

404/405 on every cancel variant; 400 on DELETE while locked[^evidence]

[^evidence]: Field evidence
