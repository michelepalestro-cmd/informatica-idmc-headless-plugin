---
type: "IDMC Lesson"
title: "A BigQuery CDC target dataset holds DBMI's own _EXT twins and an INFORMATICA_CDC_RECOVERY table: exclude them, never drop them"
description: "Each table that a running PostgreSQL-to-BigQuery CDC task replicates gets a managed table plus a `<table>_EXT` external table (the staging twin over the GCS files the job writes), and the dataset holds an `INFORMATICA_C…"
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-050"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A BigQuery CDC target dataset holds DBMI's own _EXT twins and an INFORMATICA_CDC_RECOVERY table: exclude them, never drop them

Each table that a running PostgreSQL-to-BigQuery CDC task replicates gets a managed table plus a `<table>_EXT` external table (the staging twin over the GCS files the job writes), and the dataset holds an `INFORMATICA_CDC_RECOVERY` table (the job's restart bookkeeping). They change without new business rows, so exclude `_EXT` and `INFORMATICA%` tables from BI, catalog include filters, table counts and change detection (for example `WHERE table_id NOT LIKE 'INFORMATICA%' AND table_id NOT LIKE '%_EXT'` on `__TABLES__`, [L-ENV-082](../environment-ops/L-ENV-082.md)); derive any 'tables replicated by CDC' list from the dataset metadata instead of hard-coding it; never drop or rewrite them while the job is deployed (dropping them was not tested); and expect them in every dataset inventory. On the source side the slot of a healthy job reads inactive between apply cycles: judge it by lag and freshness ([L-DBMI-016](../dbmi-cdc/L-DBMI-016.md)).

# Evidence

Live check: slots idle while both CDC jobs ran with 0 bytes lag and error-free task logs; a dataset inventory showed every managed CDC table paired with an _EXT external table plus one INFORMATICA_CDC_RECOVERY table (2026-09-29/30); a dashboard that hard-coded 10 replicated tables missed 3 of the 13 (2026-09-28)[^evidence]

[^evidence]: Field evidence
