---
type: "IDMC Lesson"
title: "A Data Transfer (copy-data template) task caches the source column metadata: recreate it after a source type change"
description: "Mapping tasks built on the Add-On Bundle copy-data template (`dsst__copy_data_new_tgt`) kept the source columns and types they were created with."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-250"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-10"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-10"}]
stale_after: "2027-02-07"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Data Transfer (copy-data template) task caches the source column metadata: recreate it after a source type change

Mapping tasks built on the Add-On Bundle copy-data template (`dsst__copy_data_new_tgt`) kept the source columns and types they were created with. After a source column changed type, the task kept writing the old type until the task was deleted and created again. Recreate (or re-fetch the fields of) such a task whenever a source changes shape, and drop a create-at-runtime target table that carries the old schema ([L-CDI-166](../cdi/L-CDI-166.md)).

# Evidence

Type change in the source only took effect after the task was recreated (2026-10-10)[^evidence]

[^evidence]: Field evidence
