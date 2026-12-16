---
type: "IDMC Lesson"
title: "POST /api/v2/job rejects advanced taskflows (403 UI_13430)"
description: "The v2 job resource starts Data Integration tasks and linear workflows (`taskType` `MTT`/`WORKFLOW`)."
tags: ["cdi", "error", "403", "UI_13430"]
x-idmc-id: "L-CDI-071"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# POST /api/v2/job rejects advanced taskflows (403 UI_13430)

The v2 job resource starts Data Integration tasks and linear workflows (`taskType` `MTT`/`WORKFLOW`). An advanced taskflow was rejected with `403 UI_13430`: it runs from its published endpoint. Run the member tasks in waves, or build the flow as a linear taskflow.

# Evidence

403 UI_13430[^evidence]

[^evidence]: Field evidence
