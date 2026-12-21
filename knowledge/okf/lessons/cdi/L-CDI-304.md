---
type: "IDMC Lesson"
title: "Starting a mapping task on demand while its scheduled pipeline run is active fails at once with 'The Mapping task failed to run. Another instance of the task is currently running.' and fails the whole lane"
description: "To beat a latency target, extra runs of a golden-record mapping task were started with `POST /api/v2/job` (taskType MTT) whenever a new record landed."
tags: ["cdi", "error"]
x-idmc-id: "L-CDI-304"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-11-10"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Starting a mapping task on demand while its scheduled pipeline run is active fails at once with 'The Mapping task failed to run. Another instance of the task is currently running.' and fails the whole lane

To beat a latency target, extra runs of a golden-record mapping task were started with `POST /api/v2/job` (taskType MTT) whenever a new record landed. When the pipeline's own run was already in progress, the extra run ended in about 1 s with state 3, 0 rows and that message in the activity log, and the controller marked that lane's cycle (7 tasks) FAILED. A mapping task runs one instance at a time, and re-starting it cannot shorten a chain whose floor is the task's own runtime (about 2 min 10 s here). Before an on-demand start, read the latest activity-log entries or the activity monitor for that taskId and skip if one is running, or coalesce triggers into the next scheduled run ([L-CDI-128](../cdi/L-CDI-128.md)). Refines [L-CDI-253](../cdi/L-CDI-253.md).

# Evidence

activityLog: runs of 1-2 s with state 3 and 0 rows between successful ~2-min runs (11,171 rows); controller alert and 'run ... FAILED (7 tasks)' two minutes later[^evidence]

[^evidence]: Field evidence
