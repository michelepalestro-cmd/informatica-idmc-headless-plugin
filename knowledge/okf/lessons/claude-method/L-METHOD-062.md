---
type: "IDMC Lesson"
title: "Claim, lease, heartbeat, complete on the tracker"
description: "Pick the highest-priority unclaimed, unblocked item and claim it atomically (assignee = your session, state = In Progress, comment `LEASE owner=<session> since=<ISO> expires=<ISO+30m>`); heartbeat at least every 15 minu…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-062"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Claim, lease, heartbeat, complete on the tracker

Pick the highest-priority unclaimed, unblocked item and claim it atomically (assignee = your session, state = In Progress, comment `LEASE owner=<session> since=<ISO> expires=<ISO+30m>`); heartbeat at least every 15 minutes on long work; complete with `DONE by <session> <ISO>: <evidence>` and release explicitly. Never edit an item under another session's live lease; comments are append-only; post findings as comments, not only in chat, so the next session inherits them; open an issue for newly discovered work instead of doing it silently; move blocked work to a blocked state with the reason and pick something else. Newer evidence: [L-METHOD-142](../claude-method/L-METHOD-142.md).

# Evidence

In use from 2026-09-07 across 115 issues and 12 parallel agents, and again through a migration[^evidence]

[^evidence]: Field evidence
