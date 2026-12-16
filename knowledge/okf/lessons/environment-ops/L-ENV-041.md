---
type: "IDMC Lesson"
title: "BigQuery CLI defaults, spend caps and schema propagation"
description: "`bq query` returns 100 rows by default and silently truncates client-side joins and counts: pass `--max_rows=100000` or aggregate in SQL."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-041"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# BigQuery CLI defaults, spend caps and schema propagation

`bq query` returns 100 rows by default and silently truncates client-side joins and counts: pass `--max_rows=100000` or aggregate in SQL. Cap automated spend with `maximum_bytes_billed=<bytes>` under the query section of `.bigqueryrc` (test with one oversized and one normal query). Right after replacing a table's schema, a dependent statement can fail with "Unrecognized name: <new column>": sleep briefly (about 15 s) and retry once. Probe an estate read-only: `bq show <project>:<dataset>` answers 'Not found' (404) when a dataset does not exist and 'Access Denied' (403) when it exists but you cannot read it (calibrate with a made-up name first); `POST https://cloudresourcemanager.googleapis.com/v1/projects/<project>:testIamPermissions` with the permissions you care about returns the granted subset, for the operator account and, from the VM through the metadata-server token, for the VM's attached service account; metadata reads (`__TABLES__`, datasets.list and get) bill 0 bytes. The project quota `QueryUsagePerDay` defaults to 200 TiB a day and per-user usage is unlimited, so there is no effective cap: set `maximum_bytes_billed` on every automated job and a default table expiration on sample datasets (a custom daily quota needs `serviceusage.quotas.update`).

# Evidence

Counts changed after adding --max_rows; a 12 GB scan was rejected by the cap; 404 versus 403 probes, testIamPermissions for two identities and the default QueryUsagePerDay read through the Service Usage API in one project (2026-10-03)[^evidence]

[^evidence]: Field evidence
