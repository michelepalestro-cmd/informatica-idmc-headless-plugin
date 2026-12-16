---
type: "IDMC Lesson"
title: "Run an agent-side script from a taskflow with a Command Task (documented, not done headless)"
description: "To run a shell script natively on a schedule, create a Command Task (runtime environment = the agent's; Script File = an executable path on the agent), add it as a taskflow step, set Allowed Users, and publish and sched…"
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-082"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Run an agent-side script from a taskflow with a Command Task (documented, not done headless)

To run a shell script natively on a schedule, create a Command Task (runtime environment = the agent's; Script File = an executable path on the agent), add it as a taskflow step, set Allowed Users, and publish and schedule the taskflow. Canvas automation of this was fragile (nested iframes, SVG edge drags, allowed users not persisting). Advanced taskflow publish is walled headless ([L-CDI-070](../cdi/L-CDI-070.md)).

# Evidence

Documented, not live-proven: a design; canvas automation fragile; not completed headless[^evidence]

[^evidence]: Field evidence
