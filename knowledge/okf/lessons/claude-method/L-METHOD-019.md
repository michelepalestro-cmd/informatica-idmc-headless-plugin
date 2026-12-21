---
type: "IDMC Lesson"
title: "Single-writer locks for cron-driven runners, with real liveness checks"
description: "A runner that cron may start while an earlier run is still going takes a non-blocking exclusive lock (`fcntl.flock(fd, LOCK_EX | LOCK_NB)`) on a per-mode lock file and exits 0 with \"another run holds the lock; skipping\"…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-019"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Single-writer locks for cron-driven runners, with real liveness checks

A runner that cron may start while an earlier run is still going takes a non-blocking exclusive lock (`fcntl.flock(fd, LOCK_EX | LOCK_NB)`) on a per-mode lock file and exits 0 with "another run holds the lock; skipping"; wrap long cron jobs in `flock -n` and `timeout` as well. A single-flight marker such as `state == RUNNING` jams forever when a run is killed, so record the pid and a heartbeat and treat a dead pid as free; `kill -0` also succeeds for a zombie (`<defunct>`), so check that `ps -o stat= -p <pid>` does not start with Z, and keep a manual finalize script as a fallback.

# Evidence

A recurring 409 on a dead run stopped after the liveness check[^evidence]

[^evidence]: Field evidence
