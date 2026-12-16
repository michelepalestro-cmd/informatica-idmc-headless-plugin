---
type: "IDMC Lesson"
title: "A SPLIT removes the connection assignment, not the lineage edges the old source already holds: a replaced source keeps a duplicate copy"
description: "When one catalog source replaces another for the same system (for example a JDBC source replaced by the native scanner, L-CDGC-206), you MERGE the IICS and Tableau connection references onto the new source and SPLIT the…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-211"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A SPLIT removes the connection assignment, not the lineage edges the old source already holds: a replaced source keeps a duplicate copy

When one catalog source replaces another for the same system (for example a JDBC source replaced by the native scanner, [L-CDGC-206](../cdgc/L-CDGC-206.md)), you MERGE the IICS and Tableau connection references onto the new source and SPLIT them from the old one. The completed SPLIT does not remove the edges already written: the old source's tables kept their task and Tableau hops (`origin` = the old source) after both SPLIT jobs COMPLETED, so lineage and search show two copies of the same flow. Expect the duplicate to stay until the old source's metadata is purged (`DELETE .../ccgf-catalog-source-management/api/v1/datasources/<id>`, a Metadata Bulk Purge, [L-CDGC-202](../cdgc/L-CDGC-202.md)); that the purge removes these edges is untested. Prove the swap by reading lineage from the new source's assets, and move whatever else points at the old assets (curated edges, [L-CDGC-179](../cdgc/L-CDGC-179.md); glossary term links) before the purge. Refines 'SPLIT undoes' in [L-CDGC-159](../cdgc/L-CDGC-159.md): it undoes the assignment, not the edges.

# Evidence

SPLIT jobs of an IICS and a Tableau connection reference from the old source COMPLETED; asset lineage reads of the old source's tables still showed the task and Tableau hops with origin = the old source (2026-10-19)[^evidence]

[^evidence]: Field evidence
