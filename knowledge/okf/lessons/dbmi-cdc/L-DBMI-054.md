---
type: "IDMC Lesson"
title: "A Database Ingestion deploy to BigQuery reads region-level INFORMATION_SCHEMA: a dataset-scoped service account gets 403"
description: "Deploying a DBMI task with a Google BigQuery target runs `SELECT ..."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-054"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Database Ingestion deploy to BigQuery reads region-level INFORMATION_SCHEMA: a dataset-scoped service account gets 403

Deploying a DBMI task with a Google BigQuery target runs `SELECT ... FROM region-<location>.INFORMATION_SCHEMA.SCHEMATA`, which needs project-level dataset metadata (`bigquery.datasets.get`). A service account that holds only dataset-level writer roles (plus job user) on its target datasets fails the deploy with 403. Grant project-level metadata read (for example `roles/bigquery.metadataViewer`), or run the DBMI connection as an identity that has it. The CDGC BigQuery scanner needs the same grant ([L-CDGC-182](../cdgc/L-CDGC-182.md)).

# Evidence

deploy 403 on the region-level SCHEMATA query with a dataset-scoped writer; deploy and run succeeded with a project-level identity (2026-10-08)[^evidence]

[^evidence]: Field evidence
