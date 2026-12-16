---
type: "IDMC Lesson"
title: "Proofs and rollbacks on a shared live stack: scoped undo, live configuration, cron lines that do nothing, write waves"
description: "(1) Prove a process is out of a data path by bytes on its existing sockets and a reversible stop test, never by a new-connection sampler (L-METHOD-123)."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-124"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Proofs and rollbacks on a shared live stack: scoped undo, live configuration, cron lines that do nothing, write waves

(1) Prove a process is out of a data path by bytes on its existing sockets and a reversible stop test, never by a new-connection sampler ([L-METHOD-123](../claude-method/L-METHOD-123.md)). (2) Scope every undo to the files of that change: a git revert of a shared commit, or retagging an older image, also undoes other sessions' later work; build a patch-only undo, test it in a scratch clone, and disable the unsafe one. (3) Read live configuration, not the repository copy: a stale repository schedule said hourly while the live `/etc/cron.d` entry ran every 20 s, and a false 'up to 1 h' latency reached the owner; read the live crontab, timer or IDMC schedule. (4) A cron line can run and do nothing (a bare `flock -n ... python3 <job> >> log` produced no work for about an hour, cause never found): wrap jobs in a script that logs non-zero exits and writes a heartbeat, and after any cron edit check that its log moves at the next due tick. Never import a legacy script whose module level performs deletes. (5) When several sessions test against one stack, give each a fixed write wave inside the hour (for example :00-:15, :20-:35, :40-:55) so their pipeline bursts do not overlap, and give one session every CRM purge. (6) Scratch scripts that hold admin passwords in world-readable /tmp are a leak: write them 0600 and shred them ([L-METHOD-089](../claude-method/L-METHOD-089.md)).

# Evidence

An undo that would have reverted 3 later deploys replaced by a tested 4-file undo; the cron-cadence error caught and corrected; a cron that wrote nothing for 53 min caught by checking its log (2026-09-29 to 2026-10-03)[^evidence]

[^evidence]: Field evidence
