---
type: "IDMC Lesson"
title: "A BigQuery DBMI target stages through GCS: the connection's service account needs bucket rights"
description: "DBMI loads BigQuery through a GCS staging bucket (`target.bucket`, `target.directory`, `targetBucket`, `targetDirectory`)."
tags: ["dbmi-cdc", "recipe"]
x-idmc-id: "L-DBMI-036"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A BigQuery DBMI target stages through GCS: the connection's service account needs bucket rights

DBMI loads BigQuery through a GCS staging bucket (`target.bucket`, `target.directory`, `targetBucket`, `targetDirectory`). Grant the connection's service account write, list and delete on that bucket (for example a bucket-scoped storage admin or object admin role) and verify with a real write, list and delete before running the task. A service account without `storage.buckets.create` cannot create the bucket, so create it separately.

# Evidence

grant verified with write/list/delete (2026-06-29); a load waited on the missing bucket (2026-09-22)[^evidence]

[^evidence]: Field evidence
