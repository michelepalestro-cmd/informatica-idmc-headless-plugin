---
type: "IDMC Lesson"
title: "Curated lineage edges are pinned to node identities: rescans orphan them, foreign edges pull in other graphs, and RELATIONSHIP_ALREADY_EXISTS proves nothing about the path"
description: "A curated edge (L-CDGC-179) joins two asset identities, and later scans do not move it."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-228"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Curated lineage edges are pinned to node identities: rescans orphan them, foreign edges pull in other graphs, and RELATIONSHIP_ALREADY_EXISTS proves nothing about the path

A curated edge ([L-CDGC-179](../cdgc/L-CDGC-179.md)) joins two asset identities, and later scans do not move it. First, when a mapping's input changed (a new directory gives a new IICS reference and new dataset nodes), the curated Salesforce-to-input edge stayed on the old node. That node no longer had lineage, so the hop disappeared. After every IICS rescan, check the hop and re-publish it to the node the task now reads, with an idempotent 'fix hop' script and a registry with undo. Second, an older curated edge from another pipeline's view into a shared library reference pulled that pipeline's whole graph into this lineage. List the inbound edges of shared reference nodes, and DELETE edges that belong to other pipelines (the same publish body with operation DELETE). Third, RELATIONSHIP_ALREADY_EXISTS (403) on an INSERT says that the pair exists ([L-CDGC-208](../cdgc/L-CDGC-208.md)), not that lineage shows it: one such pair was missing from both nodes' lineage segments 30 minutes later. Verify with the asset's lineage segment ([L-CDGC-181](../cdgc/L-CDGC-181.md)), not with the publish answer.

# Evidence

An edge orphaned by a rescan and re-published to the new input node; a foreign curated edge deleted, which removed another pipeline's branch; a 403 ALREADY_EXISTS pair absent from both lineage segments 30 min later; both links then passed the order check (2026-10-26)[^evidence]

[^evidence]: Field evidence
