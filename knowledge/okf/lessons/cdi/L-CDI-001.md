---
type: "IDMC Lesson"
title: "The CDI object chain: mapping (DTEMPLATE) -> mapping task (MTT) -> linear or advanced taskflow -> schedule"
description: "A mapping is the design (v3 type `DTEMPLATE`, inner `documentType:\"MAPPING\"`; v2 `/api/v2/mapping` for read and delete)."
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-001"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The CDI object chain: mapping (DTEMPLATE) -> mapping task (MTT) -> linear or advanced taskflow -> schedule

A mapping is the design (v3 type `DTEMPLATE`, inner `documentType:"MAPPING"`; v2 `/api/v2/mapping` for read and delete). A mapping task is its runnable instance with parameters (v2 `/api/v2/mttask`, v3 `MTT`, FRS document type `MCT`). A linear taskflow is v2 `/api/v2/workflow` (v3 `WORKFLOW`), and an advanced taskflow is v3 `TASKFLOW`. A schedule (v2 `/api/v2/schedule`) is org-level and bound through `scheduleId`. Everything a pipeline runs is ultimately a mapping task started with `POST /api/v2/job`.

# Evidence

v2 and v3 reads of every object type; 160 MTTs and 10 taskflows inventoried[^evidence]

[^evidence]: Field evidence
