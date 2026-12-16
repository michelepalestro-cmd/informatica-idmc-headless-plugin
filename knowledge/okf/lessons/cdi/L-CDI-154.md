---
type: "IDMC Lesson"
title: "Bulk + Write truncate needs GCS staging; Streaming mode cannot truncate"
description: "With the BigQuery V2 target in Streaming mode, truncate is not honoured and a second run appends."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-154"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bulk + Write truncate needs GCS staging; Streaming mode cannot truncate

With the BigQuery V2 target in Streaming mode, truncate is not honoured and a second run appends. For full reloads use `writeMode` Bulk with `writeDisposition` "Write truncate". That needs a GCS staging path on the BigQuery connection, and the connection's service account needs `roles/storage.objectAdmin` on the bucket. A short bucket lifecycle rule (about 2 days) keeps staging files from accumulating.

# Evidence

a second Streaming run doubled a table (33,106 → 66,230); Bulk + truncate cycles were stable afterwards[^evidence]

[^evidence]: Field evidence
