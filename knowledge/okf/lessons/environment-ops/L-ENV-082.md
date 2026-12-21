---
type: "IDMC Lesson"
title: "A near-real-time BI push loop over IDMC outputs: change detection on table metadata, exclusions, per-workbook threads with deadlines"
description: "Detect new IDMC output from the warehouse metadata instead of scanning rows: poll `SELECT MAX(last_modified_time) FROM <cloud-project>.<dataset>.__TABLES__ WHERE table_id NOT LIKE 'INFORMATICA%' AND table_id NOT LIKE '%…"
tags: ["environment-ops", "perf"]
x-idmc-id: "L-ENV-082"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-02"}]
stale_after: "2027-01-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A near-real-time BI push loop over IDMC outputs: change detection on table metadata, exclusions, per-workbook threads with deadlines

Detect new IDMC output from the warehouse metadata instead of scanning rows: poll `SELECT MAX(last_modified_time) FROM <cloud-project>.<dataset>.__TABLES__ WHERE table_id NOT LIKE 'INFORMATICA%' AND table_id NOT LIKE '%_EXT'` every few seconds, UNION ALL the same column for the CDI output tables the consumer actually reads (listed by name), plus a trigger file for on-demand pushes and a heartbeat (for example every 15 min). Exclude DBMI's own bookkeeping tables ([L-DBMI-050](../dbmi-cdc/L-DBMI-050.md)) and housekeeping tables your own monitors rewrite every minute (run ledgers, CDC health, audit and count feeds): they caused a push about once a minute, with warehouse cost to match. Gate the trigger with a minimum gap (for example 5 min, or 60 s in a fast mode), a maximum age that forces a refresh anyway (60 min, or 15 min fast) and a daily budget for the consumer's metered work. While IDMC lanes run, warehouse queries slowed to 100-143 s, so a single loop made one workbook wait behind another (one change took +280 s to appear): run one thread per workbook, give each query a deadline (20 s small, 45 s large) and reuse the last good result on timeout or error, never template data. Before swapping a datasource's SQL, run old and new on the warehouse and require identical output. Measured change to visible: 27 s average (11 s fastest) for a small workbook and 74 s (40 s fastest) for a 37-datasource one, plus about 20 s of CDC; for batch-mapped (governed) data add the lane, about 2 min end to end ([L-CDI-206](../cdi/L-CDI-206.md)).

# Evidence

Push status log with change-to-visible average, fastest and last per workbook; 0 failures after the per-workbook threads (2026-10-01/02); the metadata fingerprint ran every minute as a refresh trigger from 2026-09-30[^evidence]

[^evidence]: Field evidence
