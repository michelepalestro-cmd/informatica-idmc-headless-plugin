---
type: "IDMC Lesson"
title: "Native warehouse CDC beside IDMC: streams that share one target dataset overwrite each other, and new tables do not flow"
description: "If GCP Datastream (or another native CDC service, L-DBMI-042) lands into the same BigQuery project that IDMC writes to: (1) several streams that share one `singleTargetDataset` and have the same source schema name (for…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-075"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Native warehouse CDC beside IDMC: streams that share one target dataset overwrite each other, and new tables do not flow

If GCP Datastream (or another native CDC service, [L-DBMI-042](../dbmi-cdc/L-DBMI-042.md)) lands into the same BigQuery project that IDMC writes to: (1) several streams that share one `singleTargetDataset` and have the same source schema name (for example `public`) write into the same table names (`public_<table>`), so rows from different source databases merge with the last writer winning, and the per-stream `public__datastream_heartbeat` table is overwritten, which breaks per-stream freshness checks; give each source its own dataset (`<domain>_<source>_raw`) and union them in a view (fixing it afterwards means editing or recreating the streams and backfilling). (2) A stream replicates only the schemas and tables in its include list: tables in other schemas, or tables created later, do not appear until the stream configuration is changed and backfilled, so check row counts per expected table, not just the stream state. (3) When a source database is merged into another one, its old stream can end up FAILED_PERMANENTLY, leaving a raw dataset with only a stale heartbeat row; retire it only after confirming nothing reads it. IDMC follows the same rule for colliding schema names ([L-CDI-098](../cdi/L-CDI-098.md)).

# Evidence

Three running streams into one dataset merged identically named tables and had overwritten the heartbeat; tables outside the include list stayed missing until the configuration was changed, then replicated 5,267 rows each; one stream was FAILED_PERMANENTLY after its source was merged[^evidence]

[^evidence]: Field evidence
