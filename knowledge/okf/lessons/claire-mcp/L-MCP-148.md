---
type: "IDMC Lesson"
title: "Catalog discovery MCP limits: no lineage, no reverse lookup; search for feeders by name"
description: "The neighborhood segment excludes DataFlow (lineage), ParentChild and ClassifiedAs associations, so the catalog-discovery MCP cannot answer lineage, and it has no reverse lookup of dependents."
tags: ["claire-mcp", "fact"]
x-idmc-id: "L-MCP-148"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog discovery MCP limits: no lineage, no reverse lookup; search for feeders by name

The neighborhood segment excludes DataFlow (lineage), ParentChild and ClassifiedAs associations, so the catalog-discovery MCP cannot answer lineage, and it has no reverse lookup of dependents. For provenance, search_assets by name for candidate upstream feeders (FK-referenced tables, staging or aggregate tables, mapping names) and read their selfAttributes.sourceStatementText; only when nothing is found say 'derivation not documented, confirm with the steward'. The October 2026 release documents a third catalog-discovery tool, get_asset_lineage ([L-MCP-132](../claire-mcp/L-MCP-132.md)), which the skill predates and which was not exercised here: try it before falling back to the name search. Lineage over REST is the asset read's lineage segment ([L-CDGC-181](../cdgc/L-CDGC-181.md)). Refines [L-MCP-134](../claire-mcp/L-MCP-134.md).

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
