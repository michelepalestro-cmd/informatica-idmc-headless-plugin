---
type: "IDMC Lesson"
title: "The asset neighborhood segment carries data-flow lineage edges (table and column level)"
description: "GET <data360>/search/v1/assets/<identity>?scheme=internal&segments=all returns a neighborhood list whose associations carry core.associationKind."
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-156"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The asset neighborhood segment carries data-flow lineage edges (table and column level)

GET <data360>/search/v1/assets/<identity>?scheme=internal&segments=all returns a neighborhood list whose associations carry core.associationKind. Besides core.ParentChild and core.RelatedKind, data-flow edges come back with core.associationKind = core.DataFlow: core.DataSetDataProcess (dataset to mapping-task instance, table level) and core.DataElementCalculation (column to a task's calculation, column level; a mapping task's calculations are its target fields). Walking task instance -> core.DataProcessCalculation children -> their DataFlow edges gives column-level lineage over REST (for example FirstName + LastName -> full_name). This overturns 'data-flow edge types not verified' in [L-CDGC-085](../cdgc/L-CDGC-085.md); the /data360/lineage/* graph is still not routed. Gaps seen: no edge from a calculation to the target dataset's columns (target datasets carried only ParentChild edges), and endpoints stay referenced stubs until a connection assignment resolves them. A cloned IICS catalog source cannot re-use the stored password value (its Test Connection failed in 1 s): set the login again when cloning.

# Evidence

One IICS catalog-source scan (Metadata Extraction + Lineage Discovery COMPLETED in about 14 min); neighborhood reads of 4 mapping-task instances and their calculations: 89, 14, 7 and 3 column-level edges (2026-10-04)[^evidence]

[^evidence]: Field evidence
