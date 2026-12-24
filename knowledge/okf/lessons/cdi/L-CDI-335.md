---
type: "IDMC Lesson"
title: "activityMonitor gives agent and runtime ids, not names: map them yourself"
description: "`GET /api/v2/activity/activityMonitor?details=true` returns running jobs with `agentId` and `runtimeEnvironmentId` but `agentName` null and no runtime name, so a 'Runs on' column built from names stays empty."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-335"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# activityMonitor gives agent and runtime ids, not names: map them yourself

`GET /api/v2/activity/activityMonitor?details=true` returns running jobs with `agentId` and `runtimeEnvironmentId` but `agentName` null and no runtime name, so a 'Runs on' column built from names stays empty. Build an id -> name map from `GET /api/v2/agent` (`id`, `name`) and `GET /api/v2/runtimeEnvironment` (`id`, `name`) in the same read and look both ids up. A job that stays RUNNING for hours with few rows is worth a look in Monitor.

# Evidence

Live read: agentName None with agentId and runtimeEnvironmentId set; the map filled the column[^evidence]

[^evidence]: Field evidence
