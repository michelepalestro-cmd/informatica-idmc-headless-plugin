---
type: "IDMC Lesson"
title: "Rule-based errorMsg triage table mined from production failures"
description: "Substring rules on the activityLog `errorMsg`: 'was stopped by user' (not an error: a manual stop), 'another instance of the task is currently running' (the previous run overran its slot), 'is not recognized' (Snowflake…"
tags: ["cdi", "error", "HTTP 500"]
x-idmc-id: "L-CDI-313"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rule-based errorMsg triage table mined from production failures

Substring rules on the activityLog `errorMsg`: 'was stopped by user' (not an error: a manual stop), 'another instance of the task is currently running' (the previous run overran its slot), 'is not recognized' (Snowflake type mismatch, for example a date string into NUMBER), 'duplicate row detect' (Snowflake MERGE with duplicate keys), 'deadlock' (SQL Server victim, rerun), 'dtm process terminated unexpectedly' (agent memory or disk, or an agent restart), 'no more data available to read' (PostgreSQL connection dropped mid-read), 'unknownhostexception' (DNS on the agent), 'repoexception' (IICS-side HTTP 500, usually transient), 'sql compilation error' (bad warehouse or database value on the Snowflake connection). The string 'no errors encountered' means no real error.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
