---
type: "IDMC Lesson"
title: "Classify mapping-task failures by errorMsg before retrying: transport and capacity errors retry, data and permission errors do not"
description: "In about 1,100 retained activity-log entries of one project the most frequent messages were: 'Aborted by agent disconnection.' 134 (all 62 full runs of one workflow design ended this way, and every running workflow fail…"
tags: ["cdi", "pattern", "HTTP 502"]
x-idmc-id: "L-CDI-287"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Classify mapping-task failures by errorMsg before retrying: transport and capacity errors retry, data and permission errors do not

In about 1,100 retained activity-log entries of one project the most frequent messages were: 'Aborted by agent disconnection.' 134 (all 62 full runs of one workflow design ended this way, and every running workflow failed in the same second when the agent host rebooted); 'The job failed.' 86 (the linear-taskflow wrapper: read its child entries, [L-CDI-061](../cdi/L-CDI-061.md)); 'java.io.IOException: Premature EOF' 30 ([L-CDI-267](../cdi/L-CDI-267.md)); 'stopped by user ... using the API' 20; custom-query errors 15; target write errors 13; the database's 'Too many simultaneous queries (max 32)' 10; null into a non-nullable column 9. Single runs also failed with 'JDBC V2 adapter not available', 'job not found on agent' and 'User does not have permission to execute the asset ...'. A lane runner retried up to 3 times only on: Premature EOF, agent disconnection, too many simultaneous queries, timeouts, connection reset or broken pipe, HTTP 502/503/504, 'not available', 'job not found on agent', 'DTM process terminated' and database memory-limit errors. Cast errors, null-into-non-nullable, constraint violations, permission errors and repository save errors are deterministic: fix them, do not retry. Failed-target-row counts that repeat (60, 72, 12) reveal the writer's batch size ([L-CDI-262](../cdi/L-CDI-262.md)).

# Evidence

Census of 1,076 activity-log entries of one project; a resumable lane runner's retry outcomes over hundreds of items (2026-11-01)[^evidence]

[^evidence]: Field evidence
