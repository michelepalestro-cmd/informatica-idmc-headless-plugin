---
type: "IDMC Lesson"
title: "The monthly job cap: every task and taskflow run is one job"
description: "An org hit a cap of 10,000 jobs per month."
tags: ["cdi", "perf", "440"]
x-idmc-id: "L-CDI-131"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The monthly job cap: every task and taskflow run is one job

An org hit a cap of 10,000 jobs per month. The cap is invisible headless (license limits read `-1`, and neither the cap nor its lift appeared in the audit log), and CDC and CAI kept running. A linear taskflow of N tasks costs N + 1 jobs. An event lane of 16–20 tasks costs 17–21 jobs per event, and a 5-minute feed of 4 tasks costs 1,440 jobs per day. Levers: coalescing, fewer full runs, slower feeds, consolidation, and CDC/CAI for per-event freshness.

# Evidence

every lane failed within ~5 s with "You have exceeded your monthly limit of 10,000 jobs"; the license API showed all limits as -1[^evidence]

[^evidence]: Field evidence
