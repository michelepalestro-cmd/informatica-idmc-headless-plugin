---
type: "IDMC Lesson"
title: "The agent's DIS session logs are exact run evidence"
description: "Each mapping-task run writes `<agent_home>/apps/Data_Integration_Server/logs/s_mtt_<taskId>_<n>.log`: - `TM_6014` marks the session start; - `PETL_24012` marks a successful end and `PETL_24013` a failure; - `WRT_8036 Ta…"
tags: ["cdi", "process", "PETL_24012", "PETL_24013", "TM_6014", "WRT_8036"]
x-idmc-id: "L-CDI-064"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The agent's DIS session logs are exact run evidence

Each mapping-task run writes `<agent_home>/apps/Data_Integration_Server/logs/s_mtt_<taskId>_<n>.log`: - `TM_6014` marks the session start; - `PETL_24012` marks a successful end and `PETL_24013` a failure; - `WRT_8036 Target: <table>` names the target and `Applied Rows [N]` gives the count; - `DATABASENAME=` gives the source database; - "Session run completed successfully" is the verdict. Parsing them gives exact timing, concurrency and row evidence without API calls.

# Evidence

a 14/14 exact landing parity table and 12/12 and 5/5 lane parity built from these logs[^evidence]

[^evidence]: Field evidence
