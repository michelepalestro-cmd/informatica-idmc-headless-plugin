---
type: "IDMC Lesson"
title: "Log every IDMC write in one central tracker with its id and exact undo"
description: "Keep one tracker project as the single log of all IDMC activity and freeze older projects as read-only archives with cross-reference comments."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-022"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Log every IDMC write in one central tracker with its id and exact undo

Keep one tracker project as the single log of all IDMC activity and freeze older projects as read-only archives with cross-reference comments. Log each write with the object id and its exact undo, each wall with its exact call and date, and each probe with its cleanup. The actionable queue is open issues with no `blocked:*` label, and every blocked label names the human or gate it waits on. For writers that may re-run, embed a unique idempotency marker inside the comment body (the HTML), because some trackers regenerate the plain-text field on save.

# Evidence

One central log served every session through a week of parallel work[^evidence]

[^evidence]: Field evidence
