---
type: "IDMC Lesson"
title: "Pre-migration gates worth running"
description: "Check host capacity (free RAM after the existing agent, swap, about 25 GB free for a second agent's roughly 20 GB of engines, a listener baseline with `ss -ltnp`, free replication slots, `wal_level`); the target's job l…"
tags: ["migration", "process", "400"]
x-idmc-id: "L-MIG-052"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Pre-migration gates worth running

Check host capacity (free RAM after the existing agent, swap, about 25 GB free for a second agent's roughly 20 GB of engines, a listener baseline with `ss -ltnp`, free replication slots, `wal_level`); the target's job limit and entitlements; each plane against a fake-path twin; and the import route (an empty multipart should give 400 MigrationSvc_030). Drive the cutover with a stateful script that stops at each manual step, saves its state, and resumes only with an explicit confirm token after a machine check.

# Evidence

draft runbook gates (2026-09-28); not all were run because the executed migration went headless[^evidence]

[^evidence]: Field evidence
