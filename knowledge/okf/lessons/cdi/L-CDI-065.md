---
type: "IDMC Lesson"
title: "Before re-arming a job paused for an IDMC run, confirm nothing is running"
description: "Jobs paused to avoid colliding with an IDMC run are easily orphaned."
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-065"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Before re-arming a job paused for an IDMC run, confirm nothing is running

Jobs paused to avoid colliding with an IDMC run are easily orphaned. Before un-pausing, confirm the activity monitor shows 0 running jobs and no `pmdtm`/DTM process is alive on the agent host. Run the re-armed job once by hand, keep backups of the crontab and manifests, and update baseline counts so drift checks do not false-alarm.

# Evidence

an orphaned pause found; the activity monitor at 0 and no DTM process confirmed[^evidence]

[^evidence]: Field evidence
