---
type: "IDMC Lesson"
title: "CDC watchdog: job state, slot lag, end-to-end freshness, bounded auto-resume"
description: "Every 5 minutes: check that `GET /dbmi/api/v1/task/<taskId>/job` says `running`; check that the slot exists and `pg_wal_lsn_diff(pg_current_wal_lsn(), confirmed_flush_lsn)` is below a threshold; check that the newest so…"
tags: ["dbmi-cdc", "process"]
x-idmc-id: "L-DBMI-028"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDC watchdog: job state, slot lag, end-to-end freshness, bounded auto-resume

Every 5 minutes: check that `GET /dbmi/api/v1/task/<taskId>/job` says `running`; check that the slot exists and `pg_wal_lsn_diff(pg_current_wal_lsn(), confirmed_flush_lsn)` is below a threshold; check that the newest source audit row older than 5 minutes is in the warehouse. Auto-resume a failed job (`job/resume`) only when the task log shows a transient warehouse error (`Retrying the job may solve the problem`, `100032`, `backendError`, `rateLimitExceeded`) and no schema or type error (`Value of type`, `cannot be assigned to`, `does not exist`, `Permission denied`), at most 3 times per rolling hour. Alert only on state changes, write one health row per check, and pause the watchdog explicitly during planned redeploys. After an agent-host reboot, deployed CDC jobs report `awaiting_auto_restart` and return to `running` by themselves (about 20 minutes after boot in one case, with slot lag back to 0 and no manual resume): treat `awaiting_auto_restart` as transient for at least 30 minutes after an agent restart before resuming or alerting, and never drop or recreate the slot meanwhile ([L-DBMI-016](../dbmi-cdc/L-DBMI-016.md)).

# Evidence

built after one job died silently for 2 hours and another stopped on a transient 100032 (2026-09-26); two CDC jobs passed through awaiting_auto_restart back to running after one host reboot (2026-09-30)[^evidence]

[^evidence]: Field evidence
