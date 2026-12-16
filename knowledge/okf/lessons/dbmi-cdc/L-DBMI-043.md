---
type: "IDMC Lesson"
title: "Watermark MERGE makes batch incremental, but tables without `updated_at` need log-based CDC"
description: "A watermark-based incremental MERGE (read the watermark, MERGE rows newer than the watermark minus a lookback, write back MAX(ts)) cut one scan by 97.4% and stays idempotent, but a timestamp watermark cannot see UPDATEs…"
tags: ["dbmi-cdc", "process"]
x-idmc-id: "L-DBMI-043"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Watermark MERGE makes batch incremental, but tables without `updated_at` need log-based CDC

A watermark-based incremental MERGE (read the watermark, MERGE rows newer than the watermark minus a lookback, write back MAX(ts)) cut one scan by 97.4% and stays idempotent, but a timestamp watermark cannot see UPDATEs or DELETEs on tables with no `updated_at`. Use log-based CDC for mutable tables, or add an application-maintained `updated_at`.

# Evidence

second MERGE run touched 6,804 rows instead of a full reload (2026-07-04)[^evidence]

[^evidence]: Field evidence
