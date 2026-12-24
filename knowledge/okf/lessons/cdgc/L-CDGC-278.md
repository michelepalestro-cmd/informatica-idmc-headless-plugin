---
type: "IDMC Lesson"
title: "Find which assets have end-to-end lineage: crawl one hop per asset, then walk the graph"
description: "The asset read gives distance-1 hops only (L-CDGC-181), so answering 'which tables can show a pipeline from source to report' needs a crawl: read every dataset-level asset once (tables, views, external tables, Salesforc…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-278"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-12-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Find which assets have end-to-end lineage: crawl one hop per asset, then walk the graph

The asset read gives distance-1 hops only ([L-CDGC-181](../cdgc/L-CDGC-181.md)), so answering 'which tables can show a pipeline from source to report' needs a crawl: read every dataset-level asset once (tables, views, external tables, Salesforce objects, files, mappings, mapping tasks, Tableau data sources / sheets / dashboards / workbooks; skip columns), add each inbound and outbound hop as an edge, and keep names, kinds and locations. Then: roots = data assets with no inbound edge; IDMC steps = mappings and mapping tasks; ends = data assets with no outbound edge plus every report asset (Tableau assets link to each other in both directions, so none ever looks terminal). An IDMC step is end-to-end when a root is upstream of it and an end downstream; an asset is on a full pipeline when such a step is in its upstream or downstream set. Present one row per asset (starts at, through IDMC, ends at, named by workbook rather than sheet) and, on click, its upstream plus downstream subgraph laid out by distance from the roots. Enumerating every path instead gave thousands of near-duplicates. About 760 assets took 2-3 minutes with 4 threads; cache the result for a day.

# Evidence

760 assets crawled, 1,190 edges, 512 assets on a full pipeline, 355 reaching a Tableau report (one org)[^evidence]

[^evidence]: Field evidence
