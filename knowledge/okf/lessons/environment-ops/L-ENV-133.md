---
type: "IDMC Lesson"
title: "Grant a service account access to one BigQuery dataset through the dataset access list: `bq add-iam-policy-binding` on a dataset failed"
description: "For a least-privilege IDMC writer and a read-only BI reader, `bq add-iam-policy-binding --member=serviceAccount:<sa> --role=roles/bigquery.dataEditor <project>:<dataset>` failed for every dataset with the installed CLI."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-133"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Grant a service account access to one BigQuery dataset through the dataset access list: `bq add-iam-policy-binding` on a dataset failed

For a least-privilege IDMC writer and a read-only BI reader, `bq add-iam-policy-binding --member=serviceAccount:<sa> --role=roles/bigquery.dataEditor <project>:<dataset>` failed for every dataset with the installed CLI. The access-list route works: `bq show --format=prettyjson <project>:<dataset> > ds.json`, append `{"role":"WRITER","userByEmail":"<sa>"}` (or READER) to `access` only if it is missing, then `bq update --source=ds.json <project>:<dataset>` and read the list back. The writer also needs project-level roles/bigquery.jobUser and roles/storage.objectAdmin on the staging bucket ([L-CONN-034](../connections/L-CONN-034.md)). Refines [L-CONN-034](../connections/L-CONN-034.md).

# Evidence

6 of 6 dataset bindings FAILED with add-iam-policy-binding; 3 of 3 datasets 'successfully updated' through the access list, WRITER/READER entries read back (2026-10-08)[^evidence]

[^evidence]: Field evidence
