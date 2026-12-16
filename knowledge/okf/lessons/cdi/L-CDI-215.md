---
type: "IDMC Lesson"
title: "Hard deletes in a Salesforce-to-warehouse pipeline: a key-sync reconcile mapping with a count gate"
description: "When the source hard-deletes rows and empties the Recycle Bin, an incremental SystemModstamp watermark never sees the deletes."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-215"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Hard deletes in a Salesforce-to-warehouse pipeline: a key-sync reconcile mapping with a count gate

When the source hard-deletes rows and empties the Recycle Bin, an incremental SystemModstamp watermark never sees the deletes. A per-object reconcile mapping built only from standard transformations removes them: a Salesforce source with only the Id field (the reader issues SELECT Id FROM <object>, one query call per 2,000 rows), a warehouse source with the target's Ids (read the table as an object rather than a custom query, so the BigQuery reader does not create a temporary view in the connection's default dataset), a Joiner with master outer join (master = the Salesforce Ids, so every target row is kept), an Expression not_live = IIF(ISNULL(sf_id), 1, 0), a count gate (Sorters on a constant key on both branches, an Aggregator with sorted input computing n_rows and n_not_live, a Joiner with sorted input back onto the rows: same-pipeline branches need sorted input, [L-CDI-106](../cdi/L-CDI-106.md)), a Filter not_live = 1 AND n_not_live <= 0.3 * n_rows ([L-CDI-208](../cdi/L-CDI-208.md)), and a BigQuery V2 target with operation Delete on Id (the writer runs DELETE <table> AS A WHERE EXISTS (SELECT * FROM <staging> AS B WHERE A.Id = B.Id)). Add append targets for one audit row per run and for the deleted Ids. Run one task per object in parallel; the run is idempotent, so a failed task can simply be rerun.

# Evidence

Scratch copies: 2 planted non-live Ids deleted from a 17-row table (3 runs); a 23-row copy with 8 non-live Ids (35%) held back by the gate (0 deleted); an 8-object run against an in-sync warehouse: 8/8 SUCCESS in 29 s, 0 rows deleted, READ-ONLY pre/post checks 0 false deletes (2026-10-04)[^evidence]

[^evidence]: Field evidence
