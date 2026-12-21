---
type: "IDMC Lesson"
title: "Read lineage over REST hop by hop: the asset read's lineage segment lists inbound and outbound data-flow hops"
description: "`GET https://idmc-api.<domain>.informaticacloud.com/data360/search/v1/assets/<identity>?scheme=internal&segments=all` returns, besides the neighborhood segment (L-CDGC-156), a `lineage` list of `{direction inbound|outbo…"
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-181"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read lineage over REST hop by hop: the asset read's lineage segment lists inbound and outbound data-flow hops

`GET https://idmc-api.<domain>.informaticacloud.com/data360/search/v1/assets/<identity>?scheme=internal&segments=all` returns, besides the neighborhood segment ([L-CDGC-156](../cdgc/L-CDGC-156.md)), a `lineage` list of `{direction inbound|outbound, hops[{distance, items[{from, to, fromType, toType, fromLocation, toLocation, attributes.core.associationKind = core.DataFlow}]}]}`. It gave every direct data-flow hop of BigQuery tables written and read by CDI mapping tasks (table to MappingTaskInstance and back, plus view-SQL edges) and, after curated edges were published ([L-CDGC-179](../cdgc/L-CDGC-179.md)), the database-to-warehouse hop across catalog sources. Walk it asset by asset for a chain; only distance-1 hops were seen. The `/data360/lineage/*` graph routes are still not found. Supersedes [L-CDGC-085](../cdgc/L-CDGC-085.md).

# Evidence

lineage segments of 13 warehouse tables read over REST, matching the Lineage tab (2026-10-08); cross-source hops read after curated edges were published (2026-10-08)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-085](../cdgc/L-CDGC-085.md)
