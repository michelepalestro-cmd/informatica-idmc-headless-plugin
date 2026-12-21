---
type: "IDMC Lesson"
title: "readyToRun:false on the runtime-environment list means IDMC never marked the agent runnable"
description: "A `readyToRun: false` from `GET /api/v2/runtimeEnvironment` was read as a layer-2 failure (IDMC sending no packages)."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-082"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/agent/L-AGENT-021.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# readyToRun:false on the runtime-environment list means IDMC never marked the agent runnable

A `readyToRun: false` from `GET /api/v2/runtimeEnvironment` was read as a layer-2 failure (IDMC sending no packages). The per-agent read said true and the host agreed; the real gap was that no service was assigned. Was believed 2026-07-26 (same day); overturned by [L-AGENT-021](../agent/L-AGENT-021.md).

# Evidence

Per-agent read 3/3 true (2026-07-26)[^evidence]

[^evidence]: Field evidence
