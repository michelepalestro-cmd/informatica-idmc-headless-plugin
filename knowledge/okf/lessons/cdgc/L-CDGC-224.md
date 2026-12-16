---
type: "IDMC Lesson"
title: "Curated lineage edges refuse PDF files, SharePoint document libraries and Blob containers as endpoints (INVALID_RELATIONSHIP_CLASS_TYPE), and a reference MERGE matches by path"
description: "When publishing core.DataSetDataFlow edges through ccgf-contentv2 (L-CDGC-179), these endpoint classes were accepted: Salesforce Object, relational Table and View, flat file, and a lineage-reference core.DataSet."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-224"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Curated lineage edges refuse PDF files, SharePoint document libraries and Blob containers as endpoints (INVALID_RELATIONSHIP_CLASS_TYPE), and a reference MERGE matches by path

When publishing core.DataSetDataFlow edges through ccgf-contentv2 ([L-CDGC-179](../cdgc/L-CDGC-179.md)), these endpoint classes were accepted: Salesforce Object, relational Table and View, flat file, and a lineage-reference core.DataSet. These were refused with INVALID_RELATIONSHIP_CLASS_TYPE: PDF file assets, a SharePoint DocumentLibrary and an Azure Blob Container (for SharePoint folder and file assets see [L-CDGC-214](../cdgc/L-CDGC-214.md)). A connection-assignment MERGE ([L-CDGC-159](../cdgc/L-CDGC-159.md)) matches by path, so a mapping's reference to an agent-local folder does not merge onto a storage container root. To show a storage hop in lineage, have the mapping read the object itself through a path that resolves to the storage location, so that the IICS reference is the file and maps onto the cataloged storage file. Or draw the edge to or from a lineage-reference dataset. Note: in this round a core.DataSetDataProcess edge into a mapping task instance was also refused, which contradicts [L-CDGC-208](../cdgc/L-CDGC-208.md) (accepted with 201 on 2026-10-19). Re-probe before relying on either.

# Evidence

probes on one org: edges with Salesforce, table, view and flat-file endpoints accepted; PDF, document-library and container endpoints refused with INVALID_RELATIONSHIP_CLASS_TYPE; the edge to a reference dataset accepted (201), and the storage hop then showed in the lineage (2026-10-26)[^evidence]

[^evidence]: Field evidence
