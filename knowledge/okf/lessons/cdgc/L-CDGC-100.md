---
type: "IDMC Lesson"
title: "MCP for CDGC: Metadata Search actions, the September registry, and empty answers for uncataloged assets"
description: "The CDGC Metadata Search server offers `search_metadata` (natural-language query > asset ids and core attributes; it wraps the search endpoint, which is richer with raw DSL) and `get_asset_details` (`id`, `scheme` > ful…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-100"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MCP for CDGC: Metadata Search actions, the September registry, and empty answers for uncataloged assets

The CDGC Metadata Search server offers `search_metadata` (natural-language query > asset ids and core attributes; it wraps the search endpoint, which is richer with raw DSL) and `get_asset_details` (`id`, `scheme` > full metadata including lineage and profile). A September 2026 registry enumeration also listed `cdgccatalogdiscovery`, `cdgcsearchmetadata`, `cdgcdataqualityscore` and `cdgccatalogenrichment` (three glossary/classification write tools, not exercised in these sources). Catalog-keyed DQ agent tools return SUCCESS with an empty `END_OF_ANSWER` for assets that are not cataloged, so scan first. The MCP layer is not monetized in preview, but the backing calls still bill.

# Evidence

Vendor catalog (2026-07-25); registry listing (2026-09-22..28); repeated empty answers for uncataloged assets (2026-09-22..24)[^evidence]

[^evidence]: Field evidence
