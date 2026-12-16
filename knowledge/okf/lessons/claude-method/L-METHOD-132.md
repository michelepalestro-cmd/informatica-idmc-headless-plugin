---
type: "IDMC Lesson"
title: "A peer session overwrote the reviewed SQL file between review and run, so the run executed the peer's SQL: hash the artifact right before running it"
description: "On a shared database host, a reviewed promote script was validated in a scratch clone and run two minutes later, but a peer agent had meanwhile overwritten the files on the host with its own design, so the run executed…"
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-132"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-03"}]
stale_after: "2026-12-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A peer session overwrote the reviewed SQL file between review and run, so the run executed the peer's SQL: hash the artifact right before running it

On a shared database host, a reviewed promote script was validated in a scratch clone and run two minutes later, but a peer agent had meanwhile overwritten the files on the host with its own design, so the run executed the peer's SQL against the production table; the peer then ran two more DROP PARTITION + reload cycles. `who` and `last` showed nothing (the peer used its own connection); the tells were file mtimes and `system.query_log`/`system.processes`/`system.mutations`. Rules: compare the hash of your local artifact with the copy that will run immediately before running it; check query_log for writes to the target by others in the last 30 minutes and wait for quiescence; correct a peer's result by an in-place scoped UPDATE, never by re-dropping a partition a peer may be refilling; and prove safety by checking that non-target rows are unchanged. Refines [L-METHOD-072](../claude-method/L-METHOD-072.md).

# Evidence

Peer ran 2 extra partition reload cycles; correction by in-place UPDATE of 15,852 rows; non-target total (about 100M rows) unchanged (2026-08-03)[^evidence]

[^evidence]: Field evidence
