---
type: "IDMC Lesson"
title: "ccgf-contentv2 publish: the 207 Multi-Status write plane; an empty items list means nothing was written"
description: "`POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-contentv2/api/v1/publish` with the identity headers (one capture also sent `X-INFA-PRODUCT-ID` with any value) returns 207 Multi-Status + job id; read each item'…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-065"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ccgf-contentv2 publish: the 207 Multi-Status write plane; an empty items list means nothing was written

`POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-contentv2/api/v1/publish` with the identity headers (one capture also sent `X-INFA-PRODUCT-ID` with any value) returns 207 Multi-Status + job id; read each item's status in the 207 and re-GET. Proven for a term-to-column relationship (type `IClassTechnicalGlossaryBase`, `curationStatus` ACCEPTED, item 201, link count 0 -> 1 on read-back) and for REJECTED curation. A data-flow lineage edge published in one test came back as 207 with `items: []` and changed nothing; RELATIONSHIP items with `core.DataSetDataFlow` or `core.DirectionalDataFlow` are written ([L-CDGC-179](../cdgc/L-CDGC-179.md)). For term links today, prefer the content PATCH segments ([L-CDGC-056](../cdgc/L-CDGC-056.md)).

# Evidence

207 with item 201 and a read-back link (2026-07-09); 207 with items:[] for lineage edges (2026-08-20)[^evidence]

[^evidence]: Field evidence
