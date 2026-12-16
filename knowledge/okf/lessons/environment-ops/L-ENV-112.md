---
type: "IDMC Lesson"
title: "ClickHouse readonly=1 rejects every SETTINGS clause: read-only diagnostic sessions need readonly=2"
description: "A laptop read-only query helper ran `clickhouse-client --readonly=1`; any query carrying `SETTINGS max_memory_usage = ...` or `max_threads` (needed to keep reads safe on a live server) failed because readonly=1 also for…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-112"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-28"}]
stale_after: "2027-02-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ClickHouse readonly=1 rejects every SETTINGS clause: read-only diagnostic sessions need readonly=2

A laptop read-only query helper ran `clickhouse-client --readonly=1`; any query carrying `SETTINGS max_memory_usage = ...` or `max_threads` (needed to keep reads safe on a live server) failed because readonly=1 also forbids changing settings. `--readonly=2` keeps writes and DDL blocked but allows per-query settings. Do not alias a column `sample` either: it is a keyword in ClickHouse SELECT syntax.

# Evidence

Shared-address dry runs needed SETTINGS under the read-only login (2026-10-28)[^evidence]

[^evidence]: Field evidence
