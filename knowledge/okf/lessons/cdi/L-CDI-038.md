---
type: "IDMC Lesson"
title: "In a synthesized mapping the BigQuery write disposition must sit in oprRuntimeAttributes"
description: "A BigQuery target's truncate or append behaviour comes from its adapter's `oprRuntimeAttributes` (`RuntimeAttribute` `writeDisposition` = \"Write truncate\" or \"Write append\", `writeMode` = \"Bulk\")."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-038"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# In a synthesized mapping the BigQuery write disposition must sit in oprRuntimeAttributes

A BigQuery target's truncate or append behaviour comes from its adapter's `oprRuntimeAttributes` (`RuntimeAttribute` `writeDisposition` = "Write truncate" or "Write append", `writeMode` = "Bulk"). `WriteOptions.truncate` alone is ignored: the session log says "Write append" and every run appends.

# Evidence

session logs before and after; two mappings re-imported OVERWRITE with the fix[^evidence]

[^evidence]: Field evidence
