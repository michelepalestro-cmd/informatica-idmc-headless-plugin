---
type: "IDMC Lesson"
title: "The BigQuery catalog scanner leaves out view lineage for SQL it cannot parse (UNNEST of inline STRUCT arrays, __TABLES__ metadata): fill the gaps with curated edges built from the view definitions"
description: "Proven on BigQuery."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-231"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-28"}]
stale_after: "2027-02-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The BigQuery catalog scanner leaves out view lineage for SQL it cannot parse (UNNEST of inline STRUCT arrays, __TABLES__ metadata): fill the gaps with curated edges built from the view definitions

Proven on BigQuery. BI views whose SQL used `UNNEST([STRUCT(...), ...])` over inline arrays of undeclared structs, or read a dataset's `__TABLES__` metadata, were cataloged with no upstream edges from the BigQuery catalog source. An idempotent fix: read each view's SQL from the warehouse catalog (`<dataset>.INFORMATION_SCHEMA.VIEWS`) and extract the tables it references, skipping metadata tables such as `__TABLES__`. Compare those with the view's inbound lineage (lineage segment, [L-CDGC-181](../cdgc/L-CDGC-181.md)), then publish only the missing pairs as core.DataSetDataFlow items in one ccgf-contentv2 publish ([L-CDGC-179](../cdgc/L-CDGC-179.md)). A 207 reply carries no from/to per item ([L-CDGC-208](../cdgc/L-CDGC-208.md)), so confirm each edge by reading the view's inbound lineage back, and keep a registry for undo (operation DELETE). Do not assume a warehouse scanner parsed every view: count the inbound edges per view after each scan.

# Evidence

28 missing view edges published in one call and read back; the upstream lineage check from the BI layer then passed (2026-10-28)[^evidence]

[^evidence]: Field evidence
