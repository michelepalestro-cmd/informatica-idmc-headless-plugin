---
type: "IDMC Lesson"
title: "Write curated lineage edges headless: ccgf-contentv2 publish RELATIONSHIP items with core.DataSetDataFlow for tables and core.DirectionalDataFlow for columns"
description: "When a scanner leaves a hop out (for example Database Ingestion CDC tasks, whose task instances come out empty), publish the edges yourself: `POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-contentv2/api/v1/pub…"
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-179"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Write curated lineage edges headless: ccgf-contentv2 publish RELATIONSHIP items with core.DataSetDataFlow for tables and core.DirectionalDataFlow for columns

When a scanner leaves a hop out (for example Database Ingestion CDC tasks, whose task instances come out empty), publish the edges yourself: `POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-contentv2/api/v1/publish` (header `X-INFA-PRODUCT-ID: CDGC` plus the identity headers) with RELATIONSHIP items `{operation INSERT, type <association>, fromIdentity and toIdentity = the assets' external ids, sourceIdentityType and targetIdentityType EXTERNAL, attributes {core.curationStatus ACCEPTED, core.channels [MANUAL], core.inferred false}}`. Table to table works with `core.DataSetDataFlow`, column to column with `core.DirectionalDataFlow` (207 per call, every item accepted). `core.DataFlow` is refused ('Invalid or Null association Type') and a task instance cannot be an endpoint (INVALID_RELATIONSHIP_CLASS_TYPE), so the edge goes straight from the source table to the target table. The asset's lineage segment ([L-CDGC-181](../cdgc/L-CDGC-181.md)) and the Lineage tab then show the hop across catalog sources, joined to the scanner's CDI lineage. Undo: the same items with operation DELETE. Supersedes [L-CDGC-180](../cdgc/L-CDGC-180.md).

# Evidence

204 edges (15 table, 189 column) published in 4 calls, each 207 with every item accepted; the lineage segment and the Lineage tab showed the new hop (2026-10-08)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-180](../cdgc/L-CDGC-180.md)
