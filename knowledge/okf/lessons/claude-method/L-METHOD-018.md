---
type: "IDMC Lesson"
title: "Rebuild a controller that starts its own jobs without a race"
description: "Build the new image while the old container keeps serving; poll its current-run endpoint until it reports idle (give up after about 15 minutes); then recreate at once, so no run can start between the idle check and the…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-018"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rebuild a controller that starts its own jobs without a race

Build the new image while the old container keeps serving; poll its current-run endpoint until it reports idle (give up after about 15 minutes); then recreate at once, so no run can start between the idle check and the swap.

# Evidence

The flip waited for idle (0 s) and came up healthy[^evidence]

[^evidence]: Field evidence
