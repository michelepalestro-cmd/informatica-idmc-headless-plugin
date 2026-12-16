---
type: "IDMC Lesson"
title: "Bound long jobs and HTTP calls with hard deadlines"
description: "A sync or ingest script run by cron can hang (a stuck connection or lock) and silently block every downstream refresh for hours: wrap it in `timeout <n>` plus a lock that expires, emit a heartbeat and alert on a stale o…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-037"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-13"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bound long jobs and HTTP calls with hard deadlines

A sync or ingest script run by cron can hang (a stuck connection or lock) and silently block every downstream refresh for hours: wrap it in `timeout <n>` plus a lock that expires, emit a heartbeat and alert on a stale one. Python `urlopen(timeout=...)` bounds the connect and each socket read, not the whole transfer: wrap request plus read in a watchdog with a hard deadline and retry only no-response results. An endpoint sweep that reads every body hangs on server-sent-event streams: skip stream paths as well as stream content types.

# Evidence

A 12-hour silent stall; a sweep finished in 119 s instead of hanging[^evidence]

[^evidence]: Field evidence
