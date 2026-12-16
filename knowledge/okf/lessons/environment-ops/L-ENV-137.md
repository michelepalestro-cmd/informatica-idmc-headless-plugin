---
type: "IDMC Lesson"
title: "Preflight for a live IDMC-backed demo: check the causes that actually stopped cleanse, match and verify, not just whether the agent is up"
description: "Causes that made name, email and address steps hang in one live pipeline, each with its check: pipelines switched off to save the job budget (turn on; watchdog every 15 min); the hosted runtime down, so batch SaaS-sync…"
tags: ["environment-ops", "process"]
x-idmc-id: "L-ENV-137"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-10"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Preflight for a live IDMC-backed demo: check the causes that actually stopped cleanse, match and verify, not just whether the agent is up

Causes that made name, email and address steps hang in one live pipeline, each with its check: pipelines switched off to save the job budget (turn on; watchdog every 15 min); the hosted runtime down, so batch SaaS-sync tasks failed while CAI real-time calls kept working (rebind, or show values from earlier stages); the agent host's disk full, which broke address verification twice; the warehouse's daily query quota used up by BI refreshes, which failed every DQ task ([L-CONN-133](../connections/L-CONN-133.md): cap refreshes, grep for 'quota exceeded'); the monthly job count (count this month's activity-log jobs against soft/hard limits, [L-IPU-041](../ipu-licensing/L-IPU-041.md)); recent failure counts of the golden and DQ tasks; CDC lag; SaaS storage and daily API limits (do a test insert, since the storage gauge recalculates late). Include one real end-to-end test record in the check. Refines [L-CONN-133](../connections/L-CONN-133.md).

# Evidence

Disk full on two dates broke verification; quota exhaustion failed every DQ job on one day; job budget 1,588 used vs soft 8,500 / hard 9,500; SaaS API 9,455 of 15,000 left; 16 containers checked[^evidence]

[^evidence]: Field evidence
