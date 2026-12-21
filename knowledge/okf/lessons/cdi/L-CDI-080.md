---
type: "IDMC Lesson"
title: "A schedule whose start date lies years ahead never fires"
description: "A task can look scheduled while its schedule's start date lies far in the future, so it never runs."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-080"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A schedule whose start date lies years ahead never fires

A task can look scheduled while its schedule's start date lies far in the future, so it never runs. Read each schedule's start time and next run before claiming scheduled operation.

# Evidence

a schedule starting in 2037; data moved only on manual runs[^evidence]

[^evidence]: Field evidence
