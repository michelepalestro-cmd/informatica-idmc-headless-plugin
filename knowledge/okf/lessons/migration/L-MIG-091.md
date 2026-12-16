---
type: "IDMC Lesson"
title: "'Everything is in the new tables' cannot be proven while the scope stops at one database engine and the source keeps changing"
description: "A completeness critic of a 'move everything into 3 tables' migration found the auditors had inventoried only the warehouse: the application database, document-store ML collections, a graph database, model files and clou…"
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-091"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Everything is in the new tables' cannot be proven while the scope stops at one database engine and the source keeps changing

A completeness critic of a 'move everything into 3 tables' migration found the auditors had inventoried only the warehouse: the application database, document-store ML collections, a graph database, model files and cloud archives were never listed, and more than half of the model files were missing from the target. The legacy warehouse was still being written by crons, an application and the publisher while counts were taken, so no count stayed true. Before claiming a migration complete: inventory every store the product reads (each engine on the host, file stores, buckets), have the owner include or exclude each explicitly, freeze writers or record a watermark, and reconcile per dataset with an order-free checksum on both sides ([L-MIG-086](../migration/L-MIG-086.md)), recorded outside IDMC's 1,000-row activity log. Refines [L-MIG-086](../migration/L-MIG-086.md).

# Evidence

Hundreds of must-migrate objects and billions of rows; about a tenth in the target at the time; 5 datasets 'mismatch_source_changed' because the source was written after capture started (2026-11-01)[^evidence]

[^evidence]: Field evidence
