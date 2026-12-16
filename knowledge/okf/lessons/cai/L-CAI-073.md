---
type: "IDMC Lesson"
title: "Make agent restarts safe for the Process Server: an orphan reaper and a port check"
description: "Install an orphan reaper as `ExecStartPre` and `ExecStopPost` in a systemd drop-in for the agent unit, plus a 5-minute check."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-073"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Make agent restarts safe for the Process Server: an orphan reaper and a port check

Install an orphan reaper as `ExecStartPre` and `ExecStopPost` in a systemd drop-in for the agent unit, plus a 5-minute check. It kills orphaned engine processes (including a surviving engine PostgreSQL) and refuses to start, loudly, while engine ports such as 7005 and 14479 or `*.mv.db` files are still held.

# Evidence

kill -9 of the agent core and its respawn loop, then a unit restart: 0 orphans and 20/20 engines RUNNING in about 6 min, CDC and CAI unaffected (2026-09-26)[^evidence]

[^evidence]: Field evidence
