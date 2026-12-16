---
type: "IDMC Lesson"
title: "Promote between environments in three gates: plan, validate without running, gated execute"
description: "(1) Plan, read-only: enumerate the assets, show the intended deltas (usually only the warehouse connection), run a pre-flight parity check and write a plan file."
tags: ["migration", "process"]
x-idmc-id: "L-MIG-031"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Promote between environments in three gates: plan, validate without running, gated execute

(1) Plan, read-only: enumerate the assets, show the intended deltas (usually only the warehouse connection), run a pre-flight parity check and write a plan file. (2) Validate without running: import into the target, test the connections, assert parity, run nothing. (3) Gated execute: run the promoted tasks, re-check parity, log the promotion, and exit non-zero on drift; keep rollback scoped to the target assets. Inside one org, org-scoped objects (catalog configuration, glossary, DQ rules, MDM model, roles) are shared by construction and only runtime-bound objects drift.

# Evidence

plan mode exit 0 with the one expected delta (2026-07-04)[^evidence]

[^evidence]: Field evidence
