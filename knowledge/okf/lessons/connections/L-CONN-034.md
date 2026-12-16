---
type: "IDMC Lesson"
title: "BigQuery V2 connection identifiers, parameters and service-account roles"
description: "Connector GUID `com.infa.adapter.bigqueryv2`, shortName `GoogleBigQueryV2`, sdkType CCI, display name Google BigQuery V2 (connector name 'Google Big Query V2')."
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-034"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-16"}]
stale_after: "2027-01-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# BigQuery V2 connection identifiers, parameters and service-account roles

Connector GUID `com.infa.adapter.bigqueryv2`, shortName `GoogleBigQueryV2`, sdkType CCI, display name Google BigQuery V2 (connector name 'Google Big Query V2'). `connParams`: `connectorType:"Simple"`, `clientEmail`, `privateKey`, `projectId`, `storagePath` (a `gs://` staging bucket), `datasetNameForCustomQuery`, plus a large `CCM_CONN_PRESENTATION` blob; the easiest path is to GET a working connection and change only these fields. The service account needs at least `roles/bigquery.dataEditor` and `roles/bigquery.jobUser`, plus access to the staging bucket (Bulk writes with truncate needed `roles/storage.objectAdmin`). Keep the key file out of git. Newer evidence: [L-ENV-133](../environment-ops/L-ENV-133.md).

# Evidence

Connections created and tested (2026-06-27 to 2026-09-16)[^evidence]

[^evidence]: Field evidence
