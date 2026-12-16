---
type: "IDMC Lesson"
title: "Calibrate Claude's estimates from measured actuals: large tasks are overestimated about 2x; estimate bottom-up and time-box subagents"
description: "Across 79 tracked Claude tasks the median actual/estimate ratio was 0.88 for tasks estimated at 30 min or less, 0.92 for 31-60 min, 0.56 for 1-4 h (0.35 where Claude logged its own time) and 0.44 above 4 h; the largest…"
tags: ["claude-method", "process", "420"]
x-idmc-id: "L-METHOD-122"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Calibrate Claude's estimates from measured actuals: large tasks are overestimated about 2x; estimate bottom-up and time-box subagents

Across 79 tracked Claude tasks the median actual/estimate ratio was 0.88 for tasks estimated at 30 min or less, 0.92 for 31-60 min, 0.56 for 1-4 h (0.35 where Claude logged its own time) and 0.44 above 4 h; the largest actual was 420 min against 960 estimated, and elapsed-time outliers of 28-34 h were waiting, not work. So never pad Claude estimates: build them bottom-up from the plan steps (one build and deploy about 45-60 min, one read-only check 15-20 min, one new data source 60-90 min of active work, one secret swap about 15 min per group of services), split any single task above about 8 h, and report totals on one basis, split into must-do, calendar-bound and later. Size the human's part to a real calendar (a minimum version per one- to two-week cycle). Time-box subagents up front ('write your outputs by T+45 min'): fan-out agents spent about 55 min on reachability probes before writing anything.

# Evidence

Estimate-versus-actual tracker over 79 tasks; a bottom-up re-estimate of 69 tasks replaced a padded first pass that the owner rejected (total Claude time 32,590 to 15,470 min)[^evidence]

[^evidence]: Field evidence
