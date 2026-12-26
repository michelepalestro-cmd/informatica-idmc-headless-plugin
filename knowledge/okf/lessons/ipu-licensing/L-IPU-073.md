---
type: "IDMC Lesson"
title: "Two tools that count IDMC jobs in one shared local ledger stop each other: give each purpose its own budget"
description: "A local job ledger with a cap (for example `JOB_CAP = <n>` checked before each run) that several tools write to lets one tool's burst use up another's allowance: a batch of profiling jobs pushed the shared count past th…"
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-073"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-14"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-14"}]
stale_after: "2027-03-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Two tools that count IDMC jobs in one shared local ledger stop each other: give each purpose its own budget

A local job ledger with a cap (for example `JOB_CAP = <n>` checked before each run) that several tools write to lets one tool's burst use up another's allowance: a batch of profiling jobs pushed the shared count past the cap, and an unrelated builder refused to run although its own work was small. Fix: one budget per purpose, written next to its cap, and every IDMC job (profiles included) recorded in the ledger with its purpose; the org's monthly job cap stays the outer limit. Refines [L-IPU-043](../ipu-licensing/L-IPU-043.md) (budget jobs per lane).

# Evidence

proven 2026-11-14: 89 profiling jobs pushed the shared ledger past a cap of 24 and the builder refused[^evidence]

[^evidence]: Field evidence
