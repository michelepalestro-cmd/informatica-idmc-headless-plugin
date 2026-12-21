---
type: "IDMC Lesson"
title: "Staged fan-out: start each task when its dependencies finish, at most N at once"
description: "The orchestrator starts every task itself (still `POST /api/v2/job`, so everything runs in IDMC) as soon as its dependencies are done, at most N at once, waiting on the first completion."
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-125"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Staged fan-out: start each task when its dependencies finish, at most N at once

The orchestrator starts every task itself (still `POST /api/v2/job`, so everything runs in IDMC) as soon as its dependencies are done, at most N at once, waiting on the first completion. A WARNING does not stop the lane, an error stops new starts, and tasks never started are NOT_RUN: the same verdict as the linear taskflow. Put it behind a flag whose off position restores the linear taskflow without a rebuild, and never switch mid-lane.

# Evidence

a 7-check lane smoke passed with the flag on; 0 dependency violations[^evidence]

[^evidence]: Field evidence
