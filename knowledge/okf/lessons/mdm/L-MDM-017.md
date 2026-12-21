---
type: "IDMC Lesson"
title: "MDM process assets have no Run button: runs come from landing data, job schedules or the API/CLI"
description: "In Business 360 Explore, process assets (Ingress, MDMFlow) offer Properties, View, Edit, Publish, Unpublish, Export and Delete but no Run; system Ingress cannot be edited, moved or deleted; source systems have no ingest…"
tags: ["mdm", "law"]
x-idmc-id: "L-MDM-017"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM process assets have no Run button: runs come from landing data, job schedules or the API/CLI

In Business 360 Explore, process assets (Ingress, MDMFlow) offer Properties, View, Edit, Publish, Unpublish, Export and Delete but no Run; system Ingress cannot be edited, moved or deleted; source systems have no ingest-now action. Job definitions (for example Job Recovery) expose Job Schedules and Add Job Schedule. Ingress, match/merge and reindex therefore run when data lands at the ingress location, on a job schedule, or through an API or CLI.

# Evidence

menus of 74 items inspected in a Customer 360 project (2026-07-06)[^evidence]

[^evidence]: Field evidence
