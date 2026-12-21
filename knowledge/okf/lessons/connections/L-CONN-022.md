---
type: "IDMC Lesson"
title: "Connectors are per agent: every connector a mapping uses must be on the agent that runs it"
description: "Connector availability is per Secure Agent / runtime environment."
tags: ["connections", "law"]
x-idmc-id: "L-CONN-022"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Connectors are per agent: every connector a mapping uses must be on the agent that runs it

Connector availability is per Secure Agent / runtime environment. A mapping task whose source connector is on one agent and target connector on another failed within about 2 s (state 3, 0 rows) with 'DTM process terminated unexpectedly'. A task that aborts during session setup at 'Importing Connection: <conn>' (for example `trepcnx.cpp:296`) means its runtime cannot use that connection: the connection is bound to another runtime environment, or the agent lacks that connector. Use connections bound to the task's own runtime environment and co-locate source and target connectors (pushdown needs them on one agent too).

# Evidence

state=3 in 2 s with connectors on separate agents (2026-07-04); agent package inventory plus binding check (2026-07-06/08)[^evidence]

[^evidence]: Field evidence
