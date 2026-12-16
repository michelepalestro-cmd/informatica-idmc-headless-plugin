---
type: "IDMC Lesson"
title: "Report stage by stage: authored, deployed, running, integrated; never round up"
description: "Say exactly which stage is proven."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-039"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Report stage by stage: authored, deployed, running, integrated; never round up

Say exactly which stage is proven. Authored (a design object exists) is not deployed (published or deployed to a runtime), deployed is not running (a run completed with rows), and running is not integrated (the live application reads IDMC-produced data, reacts to a CAI decision or shows DQ results). Keep a dual gate per step (works in the app, visible in the IDMC UI), track each capability-by-app pair as its own gate, never simulate IDMC behaviour and present it as real, and label in-house analogs as such until the genuine runtime produces the outputs.

# Evidence

An acceptance bar of 'CAI, CDI and DQ actually integrated into each application' was met only when the apps consumed IDMC outputs[^evidence]

[^evidence]: Field evidence
