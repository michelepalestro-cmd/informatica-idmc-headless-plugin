---
type: "IDMC Lesson"
title: "Do not let AI coding sessions orchestrate a multi-day IDMC build: sessions reaped after 120 idle minutes stalled it repeatedly; move the chain into a scheduled linear taskflow with a failing gate mapping"
description: "A full-scale mastering go-live was driven by several Claude sessions, babysitter scripts, cron and per-scope switch scripts over SSH; sessions were reaped after 120 minutes without a check-in, work stopped part-way, dec…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-160"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-12"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Do not let AI coding sessions orchestrate a multi-day IDMC build: sessions reaped after 120 idle minutes stalled it repeatedly; move the chain into a scheduled linear taskflow with a failing gate mapping

A full-scale mastering go-live was driven by several Claude sessions, babysitter scripts, cron and per-scope switch scripts over SSH; sessions were reaped after 120 minutes without a check-in, work stopped part-way, decisions (holds, rollbacks, GO lists) lived only in a server log, and an alert script ran every 5 minutes with an empty destination so nothing reached anyone. An IDMC linear taskflow on a native schedule runs with no session alive, a gate mapping that fails the run replaces the UI-only Decision step ([L-CDI-069](../cdi/L-CDI-069.md)/[L-CDI-073](../cdi/L-CDI-073.md)), and the monitor gives per-step rows and restarts. Before handing off, read back that alerts reach a real channel and record every pending decision on the tracker.

# Evidence

Sessions reaped after 120 min; 3 scopes switched then rolled back with no recorded reason; alert job every 5 min with an empty destination; 6 downstream cron clocks not waiting for the build[^evidence]

[^evidence]: Field evidence
