---
type: "IDMC Lesson"
title: "A whole-project failure at one minute was a VM reboot by another session's resize: check the host's boot time before debugging the jobs"
description: "Every workflow of a project failed within the same minute."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-122"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A whole-project failure at one minute was a VM reboot by another session's resize: check the host's boot time before debugging the jobs

Every workflow of a project failed within the same minute. The cause was not IDMC: `uptime -s` (and `last reboot`) on the host of the target database and the Secure Agent showed a boot at that minute, which matched another session's VM resize. Before diagnosing a simultaneous failure of many jobs, read the agent host's boot time, the database's uptime and the agent's disconnect events; and before resizing or rebooting a shared host, tell every session and job that uses it and drain them first ([L-ENV-069](../environment-ops/L-ENV-069.md)). Refines [L-ENV-069](../environment-ops/L-ENV-069.md).

# Evidence

All project workflows failed at 20:32Z; host boot time 20:31:58Z; 134 agent disconnects recorded over the migration (2026-10-31)[^evidence]

[^evidence]: Field evidence
