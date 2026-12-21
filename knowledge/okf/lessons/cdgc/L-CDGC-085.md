---
type: "IDMC Lesson"
title: "No lineage-graph REST: read lineage through MCP get_asset_details"
description: "`/data360/lineage/*` (25+ variants) returned 404 from every client in July 2026, so the interactive graph is UI-only (DGC > asset > Lineage tab, with a Data Element level)."
tags: ["cdgc", "wall", "404"]
x-idmc-id: "L-CDGC-085"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
status: "deprecated"
superseded_by: "/lessons/cdgc/L-CDGC-181.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# No lineage-graph REST: read lineage through MCP get_asset_details

`/data360/lineage/*` (25+ variants) returned 404 from every client in July 2026, so the interactive graph is UI-only (DGC > asset > Lineage tab, with a Data Element level). The CDGC Metadata Search MCP action `get_asset_details` returned lineage together with profile and descriptions and was the only programmatic lineage read found; the asset `neighborhood` segment exposes typed edges (ParentChild confirmed; data-flow edge types not verified). Not re-probed in September 2026. Was believed 2026-07-25 to 2026-10-07; overturned by [L-CDGC-156](../cdgc/L-CDGC-156.md), [L-CDGC-181](../cdgc/L-CDGC-181.md).

# Evidence

404 from the laptop and from an agent VM on 25+ variants[^evidence]

[^evidence]: Field evidence
