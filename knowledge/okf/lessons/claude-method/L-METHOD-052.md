---
type: "IDMC Lesson"
title: "Quiesce before measuring: one gate at a time on a shared backend"
description: "Concurrent gates, agent fleets or background crons hitting the same backend manufacture timeouts (login fixtures taking 66 s instead of 4 s) and fake failures."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-052"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Quiesce before measuring: one gate at a time on a shared backend

Concurrent gates, agent fleets or background crons hitting the same backend manufacture timeouts (login fixtures taking 66 s instead of 4 s) and fake failures. Stop other runs and crons, run exactly one gate or benchmark, restore paused crons afterwards, and only then trust the numbers. Keep write-heavy test agents to two or fewer at a time on a shared database host, which otherwise saturated and made SSH unresponsive.

# Evidence

Uncontended runs near 99% versus contended runs with dozens of false failures; an estate-wide hang cleared when agents stopped[^evidence]

[^evidence]: Field evidence
