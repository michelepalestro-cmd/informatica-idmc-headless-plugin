---
type: "IDMC Lesson"
title: "CDC into BigQuery bills at least 30 MiB per changed table per apply cycle"
description: "Each apply of a changed table is one SCRIPT job (CREATE TEMPORARY TABLE <t>_TEMP from the <t>_EXT external staging table, then MERGE into <t>) billed 30 MiB (3 tables at the 10 MiB per-table minimum) however few rows ch…"
tags: ["dbmi-cdc", "perf"]
x-idmc-id: "L-DBMI-055"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDC into BigQuery bills at least 30 MiB per changed table per apply cycle

Each apply of a changed table is one SCRIPT job (CREATE TEMPORARY TABLE <t>_TEMP from the <t>_EXT external staging table, then MERGE into <t>) billed 30 MiB (3 tables at the 10 MiB per-table minimum) however few rows changed, plus one MERGE into INFORMATICA_CDC_RECOVERY (20 MiB) per cycle; the CREATE and DROP EXTERNAL TABLE jobs are free. Two tasks (12 tables on a 5 s cycle, 3 high-churn tables on a 15-minute cycle) under test traffic ran 612 SCRIPT jobs (18,360 MiB) and 160 recovery MERGEs (3,200 MiB) in 2 h 40 min. Keep high-churn monitoring tables on a separate task with a long cycle, make the cycle no shorter than the freshness you need, and count bytes billed with jobs.list on the connection's identity before you leave a short cycle running ([L-DBMI-019](../dbmi-cdc/L-DBMI-019.md) splits hot and cold tables for latency; this is the cost side).

# Evidence

BigQuery jobs.list of the connection's identity over 2 h 40 min, statements and bytes billed per job (2026-10-08)[^evidence]

[^evidence]: Field evidence
