---
type: "IDMC Lesson"
title: "Curated lineage edges to SharePoint folder or file assets are refused (CONTENT_FAILED): get the hop from a scanned mapping instead"
description: "A contentv2 publish of a curated data-flow edge from a warehouse table to a cataloged SharePoint Folder or PDF File asset returned CONTENT_FAILED in every variant tried (DataSetDataFlow and DirectionalDataFlow, EXTERNAL…"
tags: ["cdgc", "wall"]
x-idmc-id: "L-CDGC-214"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-10-17"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-17"}]
stale_after: "2027-02-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Curated lineage edges to SharePoint folder or file assets are refused (CONTENT_FAILED): get the hop from a scanned mapping instead

A contentv2 publish of a curated data-flow edge from a warehouse table to a cataloged SharePoint Folder or PDF File asset returned CONTENT_FAILED in every variant tried (DataSetDataFlow and DirectionalDataFlow, EXTERNAL and INTERNAL ids), while a table-to-table edge with the same call returned 201. To show a SharePoint hop that a non-scanned process makes (for example a CAI transfer), add a small CDI mapping that reads the SharePoint library into a table, scan the IICS source, and MERGE the mapping's SharePoint connection reference onto the Site ([L-CDGC-167](../cdgc/L-CDGC-167.md)): the scanner then draws SharePoint -> mapping -> table.

# Evidence

Every SharePoint-endpoint edge CONTENT_FAILED; the confirm-mapping route drew the hop after rescans (2026-10-16, 2026-10-17)[^evidence]

[^evidence]: Field evidence
