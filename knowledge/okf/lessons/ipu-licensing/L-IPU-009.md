---
type: "IDMC Lesson"
title: "At small volumes, run counts and API-write batching drive IPU, not gigabytes"
description: "Below about a gigabyte a month, ingestion is close to 0 IPU and scheduled compute hours for DQ and ETL dominate."
tags: ["ipu-licensing", "perf"]
x-idmc-id: "L-IPU-009"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-21"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-21"}]
stale_after: "2027-01-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# At small volumes, run counts and API-write batching drive IPU, not gigabytes

Below about a gigabyte a month, ingestion is close to 0 IPU and scheduled compute hours for DQ and ETL dominate. For API-write-heavy targets, batching is the lever: one call per document with nested lines instead of one call per line (about 4x), then bulk batches, moved one flow from about 20 to about 4.8 to about 0.1 IPU per month; a whole small pipeline came to about 24-36 IPU per month pooled. Present the value as orchestration and data quality, not volume.

# Evidence

Calculator re-implemented and run on a worked example (2026-09-21)[^evidence]

[^evidence]: Field evidence
