---
type: "IDMC Lesson"
title: "Risky runtime behaviour goes behind env flags with an instant rollback"
description: "New execution modes (staged instead of linear lanes, a new plan file, a coalescing knob) default to off in code and are switched by env vars."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-017"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Risky runtime behaviour goes behind env flags with an instant rollback

New execution modes (staged instead of linear lanes, a new plan file, a coalescing knob) default to off in code and are switched by env vars. A small flag script edits the env file in place, waits until the service is idle, recreates only that container and prints the running value; `off` is the rollback and needs no rebuild. Never switch runtime flags in the middle of a run.

# Evidence

Staged execution switched on with a flag script; the rollback path was documented in the cutover report[^evidence]

[^evidence]: Field evidence
