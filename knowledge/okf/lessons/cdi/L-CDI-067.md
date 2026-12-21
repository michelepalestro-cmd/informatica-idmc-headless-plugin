---
type: "IDMC Lesson"
title: "Watch run health per taskflow and alert on state change; a healthy container is not a healthy pipeline"
description: "Run a small watcher (e.g."
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-067"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Watch run health per taskflow and alert on state change; a healthy container is not a healthy pipeline

Run a small watcher (e.g. every 15 min) that reads the activity log for each important taskflow and alerts only when a flow changes state (fails, stops running, recovers). When one host drives two orgs, run one watcher per org with separate state files. Container health checks only prove a process and a port. Judge pipelines by run completions, row growth and freshness.

# Evidence

a watcher added after a broken connection failed hourly runs silently; a pipeline container reported healthy for 38 h while every cycle failed[^evidence]

[^evidence]: Field evidence
