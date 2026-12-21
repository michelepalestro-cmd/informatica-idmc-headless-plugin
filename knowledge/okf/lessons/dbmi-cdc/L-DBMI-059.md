---
type: "IDMC Lesson"
title: "A CDC job left 'failed, Not retriable' by a source database outage resumes from its restart point with job/resume"
description: "When the PostgreSQL source crashed (a full disk put it in a PANIC loop), the PowerExchange reader hit a fatal error and two Database Ingestion CDC jobs went to failed with 'Not retriable'."
tags: ["dbmi-cdc", "recipe"]
x-idmc-id: "L-DBMI-059"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A CDC job left 'failed, Not retriable' by a source database outage resumes from its restart point with job/resume

When the PostgreSQL source crashed (a full disk put it in a PANIC loop), the PowerExchange reader hit a fatal error and two Database Ingestion CDC jobs went to failed with 'Not retriable'. After the database was healthy again, `POST /dbmi/public/api/v2/job/resume` {"jobId": <id>} restarted each job from its stored position; about 1 GB of slot lag drained in minutes with no re-baseline. A watchdog that decides 'transient or not' from task logs must read them on the host of the agent that runs the job (`<agent_home>/apps/Database_Ingestion/logs/tasks`, [L-DBMI-030](../dbmi-cdc/L-DBMI-030.md)): after moving the runtime, a watchdog still reading the old host saw empty failure text and never resumed. Refines [L-DBMI-056](../dbmi-cdc/L-DBMI-056.md).

# Evidence

Both jobs resumed after about 26 h down; slot lag drained; watchdog path found stale (2026-10-26)[^evidence]

[^evidence]: Field evidence
