---
type: "IDMC Lesson"
title: "A dataset of views looks unscanned if you count only Table assets"
description: "BigQuery (and other warehouse) views are cataloged as `com.infa.odin.models.relational.View`, not `...relational.Table`."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-139"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A dataset of views looks unscanned if you count only Table assets

BigQuery (and other warehouse) views are cataloged as `com.infa.odin.models.relational.View`, not `...relational.Table`. A search filtered to the Table class returned 0 assets for a dataset that held only views, which read as 'the dataset was never scanned'. Include both classes (`should` on Table and View) before concluding an asset is missing from the catalog.

# Evidence

Search on the Table class: 0 assets for a 44-view dataset; Table+View: all 44 views present[^evidence]

[^evidence]: Field evidence
