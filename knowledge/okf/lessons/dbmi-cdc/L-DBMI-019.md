---
type: "IDMC Lesson"
title: "Tables apply one after another in each cycle; split hot and cold tables into two tasks"
description: "Within a cycle DBMI applies tables sequentially: with 13 tables the first landed in about 15 s and the last in 30-35 s."
tags: ["dbmi-cdc", "perf"]
x-idmc-id: "L-DBMI-019"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tables apply one after another in each cycle; split hot and cold tables into two tasks

Within a cycle DBMI applies tables sequentially: with 13 tables the first landed in about 15 s and the last in 30-35 s. Splitting into a hot task (7 tables users watch; cycle 5 s, flush 2 s) and a cold task (7 back-office tables; cycle 10 s, flush 5 s), each with its own publication and slot, brought source-to-BigQuery latency to 10-22 s.

# Evidence

per-table 15.4 / 22.3 / 32.9 / 34.8 s (2026-09-28); split live from 2026-09-29 03:11Z, measured 10-22 s[^evidence]

[^evidence]: Field evidence
