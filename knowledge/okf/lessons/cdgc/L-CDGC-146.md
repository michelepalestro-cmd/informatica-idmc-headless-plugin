---
type: "IDMC Lesson"
title: "New or consolidated mappings reach catalog lineage only after a rescan of the CDI catalog source; cross-system stitching needs endpoint connection assignment"
description: "After replacing many copy tasks with a few multi-transformation mappings, the catalog (and CLAIRE's lineage answers) keeps describing the old tasks until the Informatica CDI catalog source is rescanned (Metadata Extract…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-146"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# New or consolidated mappings reach catalog lineage only after a rescan of the CDI catalog source; cross-system stitching needs endpoint connection assignment

After replacing many copy tasks with a few multi-transformation mappings, the catalog (and CLAIRE's lineage answers) keeps describing the old tasks until the Informatica CDI catalog source is rescanned (Metadata Extraction + Lineage Discovery). Even then the source-database to mapping to warehouse graph is not stitched until the endpoint connections are assigned to the catalog's database resources; mapping-level assets exist while the end-to-end graph does not. Plan the rescan and assignment before telling a lineage story. Newer evidence: [L-CDGC-237](../cdgc/L-CDGC-237.md).

# Evidence

rescan job completed: 11 consolidated + 2 showcase mappings listed; stitched graph pending connection assignment[^evidence]

[^evidence]: Field evidence
