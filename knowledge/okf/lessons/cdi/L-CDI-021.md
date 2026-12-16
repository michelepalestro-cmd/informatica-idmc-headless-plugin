---
type: "IDMC Lesson"
title: "Route 1: tasks over the copy-data template with customQuery SQL move data fully headless"
description: "Take one working task over `dsst__copy_data_new_tgt`."
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-021"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Route 1: tasks over the copy-data template with customQuery SQL move data fully headless

Take one working task over `dsst__copy_data_new_tgt`. `GET /api/v2/mttask/<templateTaskId>`, change the name, `$Source$.customQuery` (or source object) and target object, then `POST /api/v2/mttask` to create, or `POST /api/v2/mttask/<id>` to update, and run with `POST /api/v2/job`. Landing, raw, staging, gold, DQ marts, reverse-ETL, SaaS upserts, flat-file ingest and evidence snapshots were all built this way. The cost: empty two-box canvases, logic invisible to lineage, and about 20 s plus one job per task.

# Evidence

hourly cycles 46/46 SUCCESS, ~1.5M rows per cycle; later 159 tasks ran for days[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-178](../cdi/L-CDI-178.md)
