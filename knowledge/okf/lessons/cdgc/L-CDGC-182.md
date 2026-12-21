---
type: "IDMC Lesson"
title: "The BigQuery catalog scanner needs project-level dataset metadata, even inside one project"
description: "Metadata Extraction lists datasets with `region-<location>.INFORMATION_SCHEMA.SCHEMATA` (and SCHEMATA_OPTIONS)."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-182"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The BigQuery catalog scanner needs project-level dataset metadata, even inside one project

Metadata Extraction lists datasets with `region-<location>.INFORMATION_SCHEMA.SCHEMATA` (and SCHEMATA_OPTIONS). A connection whose service account holds dataset-level roles plus job user in the same project still failed: 'Unable to resolve EXTERNAL_TABLES/VIEWS/... objects from BIG_QUERY ... Exception during execution of query: select s.schema_name ...' and 'Scan finished with abnormal exit status. Reason: No input was processed'. The same source on an identity with project-level metadata read (for example `roles/bigquery.metadataViewer`) COMPLETED; include filters still limit the scan to the wanted datasets. This refines [L-CDGC-154](../cdgc/L-CDGC-154.md), which needs job user in the dataset's project: both grants matter.

# Evidence

scan FAILED on a dataset-scoped identity and COMPLETED on a project-level identity 22 minutes later (2026-10-08)[^evidence]

[^evidence]: Field evidence
