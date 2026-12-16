---
type: "IDMC Lesson"
title: "Serialize browser work; parallelize backend and IDMC REST work"
description: "Five or six agents doing backend, warehouse or IDMC REST work in parallel ran cleanly, but several agents writing browser tests or driving the IDMC UI against one shared working tree and one backend clobbered each other…"
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-080"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Serialize browser work; parallelize backend and IDMC REST work

Five or six agents doing backend, warehouse or IDMC REST work in parallel ran cleanly, but several agents writing browser tests or driving the IDMC UI against one shared working tree and one backend clobbered each other's untracked files, collided on shared browser-state files and triggered identity-provider brute-force lockouts. Give browser and UI-authoring work one serialized owner.

# Evidence

Clobbered files and temporarily disabled test users observed[^evidence]

[^evidence]: Field evidence
