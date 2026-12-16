---
type: "IDMC Lesson"
title: "Never edit a lane runner's manifest or state file while the runner is running: it rewrites the file from memory"
description: "A resumable lane runner (detached, state in JSON, manifest in JSONL) that drives IDMC capture tasks keeps its state in memory and rewrites the state file on every step, so an edit made to the manifest or state while it…"
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-136"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never edit a lane runner's manifest or state file while the runner is running: it rewrites the file from memory

A resumable lane runner (detached, state in JSON, manifest in JSONL) that drives IDMC capture tasks keeps its state in memory and rewrites the state file on every step, so an edit made to the manifest or state while it runs is silently overwritten. Stop the runner, edit, then restart it; new items also need their staged parameter files on the agent first, or each try fails 'param install failed' and the item is marked failed after three tries.

# Evidence

Seen on the 12-lane capture runner (2026-11-01)[^evidence]

[^evidence]: Field evidence
