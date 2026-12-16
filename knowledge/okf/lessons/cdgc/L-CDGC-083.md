---
type: "IDMC Lesson"
title: "Export governance intelligence per entity and reconcile every count"
description: "To move catalog intelligence out of CDGC (migration, backup, another catalog), extract per-entity rows: column > classification, term > asset links, lineage edge pairs with both endpoints, rule > column bindings."
tags: ["cdgc", "process", "500", "526"]
x-idmc-id: "L-CDGC-083"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-13"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Export governance intelligence per entity and reconcile every count

To move catalog intelligence out of CDGC (migration, backup, another catalog), extract per-entity rows: column > classification, term > asset links, lineage edge pairs with both endpoints, rule > column bindings. Page every query to completion and reconcile each class count against a separately measured inventory; a first pass that returns counts plus samples, or caps a bucket (e.g. 500 of 1,526 classification types), silently loses most of the data. Carry CLAIRE classifications over as data: a rule-based classifier in another catalog does not reproduce them.

# Evidence

All 10 counts matched the inventory after the per-entity re-extract[^evidence]

[^evidence]: Field evidence
