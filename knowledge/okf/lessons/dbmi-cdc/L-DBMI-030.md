---
type: "IDMC Lesson"
title: "Where DBMI task logs live on the agent"
description: "Task logs are under `<agent_home>/apps/Database_Ingestion/logs/tasks/`, named like `*_<jobId>-CDC_COMBINED-*.log`, and are root-readable only; grep ` ERROR ` in the newest file before resuming a job."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-030"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Where DBMI task logs live on the agent

Task logs are under `<agent_home>/apps/Database_Ingestion/logs/tasks/`, named like `*_<jobId>-CDC_COMBINED-*.log`, and are root-readable only; grep ` ERROR ` in the newest file before resuming a job. A running job's PowerExchange processes show as `PwxAgent_dbmi_<task>_<job>` under the agent's OS user. Per-table progress is logged in the newest `<task>_<jobId>*.log` as `transition event [<EVENT>]. Details: [table=<schema>.<table>`: `M4_UNLOAD_COMPLETE` marks the end of a table's initial unload and `NORMAL_CONTINUOUS_CDC_TABLE` marks it streaming. A start, restart or task split is complete when every table's latest event is NORMAL_CONTINUOUS_CDC_TABLE and the file has no ` ERROR `, ` SEVERE ` or ` FATAL ` lines (`grep -oE 'transition event \[[A-Z0-9_]+\]. Details: \[table=[a-z_.]+' <log>` lists them). Prove an old job is gone by its log's last write time and zero `PwxAgent_dbmi_<task>_<job>` processes, and prove there is one consumer on the slot.

# Evidence

used by the watchdog and the split watch (2026-09-26 to 2026-09-29); 13 tables reached NORMAL_CONTINUOUS_CDC_TABLE 3 min 13 s after a new job started (initial unload included), and a hot/cold split took 14 tables to continuous CDC with 0 errors (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
