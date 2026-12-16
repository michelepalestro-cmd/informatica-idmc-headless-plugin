---
type: "IDMC Lesson"
title: "Shadow mode: build the whole chain against shadow datasets first"
description: "A generator's shadow mode writes every layer to shadow datasets (typed landing, raw, staging, gold) from shadow source views, as unscheduled `_shadow` tasks."
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-136"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Shadow mode: build the whole chain against shadow datasets first

A generator's shadow mode writes every layer to shadow datasets (typed landing, raw, staging, gold) from shadow source views, as unscheduled `_shadow` tasks. Keep the shadow source views in their **own** schema, or a shadow build can silently redefine the views the live tasks read. Run it, compare it with the live outputs or a reference build, cut over only when clean, and delete the shadow objects afterwards.

# Evidence

a shadow cycle ran 46/46 without touching live views; the cutover followed shadow parity[^evidence]

[^evidence]: Field evidence
