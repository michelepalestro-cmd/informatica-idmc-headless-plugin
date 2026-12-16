---
type: "IDMC Lesson"
title: "Timer-driven CAI processes cost runs even when idle: 1 run a minute is 1,440 a day (about 43,800 a month) per process, 1 every 10 s is 262,800 a month"
description: "Every start of a process counts as one CAI API call, including timer starts that find nothing to do."
tags: ["cai", "pattern", "440"]
x-idmc-id: "L-CAI-161"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-09"}]
stale_after: "2027-02-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Timer-driven CAI processes cost runs even when idle: 1 run a minute is 1,440 a day (about 43,800 a month) per process, 1 every 10 s is 262,800 a month

Every start of a process counts as one CAI API call, including timer starts that find nothing to do. A poller or retry sweep started every minute costs about 43,800 runs a month per process, and one started every 10 s about 262,800, before any message flows; 13 such publishers at 10 s would add about 3.4M a month. When a design needs frequent polling, start the process once a minute and loop the poll or sweep inside that run (Wait steps), or use an event source instead of a timer. Show timer runs as a separate fixed line next to the per-message calls ([L-CAI-148](../cai/L-CAI-148.md)). Refines [L-CAI-148](../cai/L-CAI-148.md).

# Evidence

measured day: 48 timer runs beside 1,960 message runs; projection: a retry sweep at 10 s = 262,800 idle runs a month vs about 43,800 at one run a minute with the sweep inside (2026-10-09)[^evidence]

[^evidence]: Field evidence
