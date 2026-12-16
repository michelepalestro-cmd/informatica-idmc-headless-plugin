---
type: "IDMC Lesson"
title: "A hard stop of the source host leaves CDC jobs FAILED with PWX-36749 'Call to read from a replication slot failed' (Not retriable): unlike after an agent reboot, they stay down until job/resume"
description: "The cloud provider hard-stopped the VM hosting the PostgreSQL source for about 10 minutes."
tags: ["dbmi-cdc", "error"]
x-idmc-id: "L-DBMI-063"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A hard stop of the source host leaves CDC jobs FAILED with PWX-36749 'Call to read from a replication slot failed' (Not retriable): unlike after an agent reboot, they stay down until job/resume

The cloud provider hard-stopped the VM hosting the PostgreSQL source for about 10 minutes. Two Database Ingestion CDC jobs failed with PWX-36749 'Call to read from a replication slot failed', marked Not retriable. They did NOT come back when the database returned. After an agent-host reboot, by contrast, deployed jobs pass through awaiting_auto_restart and recover by themselves ([L-DBMI-028](../dbmi-cdc/L-DBMI-028.md)). Here the jobs stayed failed for 3 days, because the alert went to an inbox nobody read. `POST /dbmi/public/api/v2/job/resume` {"jobId": <id>} resumed both from their restart points: 2.68 GB of slot lag drained in about 3 minutes, with no re-baseline ([L-DBMI-059](../dbmi-cdc/L-DBMI-059.md)). A rule that is safe to automate: auto-resume when the failed job's endTime falls in a window around a source restart (30 minutes before to 15 minutes after the database's start time, or the start of the tunnel the agent reads through), at most 3 times per hour. Decide on the failure time, not on log text: the existing log-based watchdog never fired, because it read task logs from the old agent host after a runtime move ([L-DBMI-059](../dbmi-cdc/L-DBMI-059.md)). The first apply cycle after the resume took 73 s; steady state then returned to about 21 s. Send CDC alerts to a channel that someone works. Also drop latency samples that span an outage, or a catch-up shows an 'average latency' of tens of thousands of seconds.

# Evidence

two CDC jobs down from a 10-minute source-host stop until they were resumed 3 days later; 2.68 GB of slot lag drained in about 3 minutes; the restart-window auto-resume passed 5 of 5 simulated cuts; latency 73 s on the first cycle, then 20.6 s (2026-11-02)[^evidence]

[^evidence]: Field evidence
