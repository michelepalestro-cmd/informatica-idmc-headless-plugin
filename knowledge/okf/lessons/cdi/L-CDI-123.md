---
type: "IDMC Lesson"
title: "Model a lane as a read/write dependency DAG"
description: "- **Reads:** its source object, or every `dataset.table` in its SQL with warehouse views expanded to base tables through `INFORMATION_SCHEMA.VIEWS`."
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-123"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Model a lane as a read/write dependency DAG

- **Reads:** its source object, or every `dataset.table` in its SQL with warehouse views expanded to base tables through `INFORMATION_SCHEMA.VIEWS`. - **Writes:** its target. - **Dependencies:** for tasks *i < j* in lane order, *j* depends on *i* on read-after-write, write-after-read or write-after-write of one object. - **Special cases:** SaaS parent-child chains stay ordered; a task writing outside the warehouse waits for every earlier internal task; an unresolvable task is a barrier. Stage = longest-path level, and lane order is a valid topological order.

# Evidence

0 unresolved tasks; 0 dependency violations against the executor[^evidence]

[^evidence]: Field evidence
