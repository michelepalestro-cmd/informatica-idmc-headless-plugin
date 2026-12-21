---
type: "IDMC Lesson"
title: "Every connector a mapping uses must be on the one runtime environment that runs it"
description: "With the source connector on one agent and the target connector on another, a task failed within about 2 s."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-044"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Every connector a mapping uses must be on the one runtime environment that runs it

With the source connector on one agent and the target connector on another, a task failed within about 2 s. A session abort at "Importing Connection: <conn>" (`trepcnx.cpp:296`) means the task's runtime cannot use that connection: it is bound to another runtime environment, or that connector's package is missing on the agent. Colocate connectors on one runtime, or give the other side its own task.

# Evidence

state 3 in ~2 s, 0 rows, "DTM process terminated unexpectedly"; the agent package inventory plus a binding check[^evidence]

[^evidence]: Field evidence
