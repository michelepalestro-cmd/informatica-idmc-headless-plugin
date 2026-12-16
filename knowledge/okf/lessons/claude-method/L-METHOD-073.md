---
type: "IDMC Lesson"
title: "Never purge another session's data; delete only the ids you created"
description: "Test cleanup deletes the exact ids the test created; a time-window sweep deleted another session's synthetic rows."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-073"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never purge another session's data; delete only the ids you created

Test cleanup deletes the exact ids the test created; a time-window sweep deleted another session's synthetic rows. Use a unique namespace for your own test data (for example a distinct email domain), wait for a concurrent writer to stop before sweeping its namespace, never delete append-only audit rows other writers share, and before deleting resources that look unused check whether another session's scripts own and recreate them (keep an inspect or dump of what you remove).

# Evidence

About 27 rows belonging to other sessions over-deleted by a time-window sweep, then corrected[^evidence]

[^evidence]: Field evidence
