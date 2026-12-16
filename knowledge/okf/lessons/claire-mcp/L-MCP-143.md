---
type: "IDMC Lesson"
title: "search_assets returns origin, resourceType and assetLifecycle buckets free; buckets are complete at any size"
description: "Every MCP search returns origin, resourceType and assetLifecycle aggregation buckets even without an aggregationSpec; add one aggregation (shape [{name:'agg', attributeNames:['core.classType']}], at most one, 20 buckets…"
tags: ["claire-mcp", "fact"]
x-idmc-id: "L-MCP-143"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# search_assets returns origin, resourceType and assetLifecycle buckets free; buckets are complete at any size

Every MCP search returns origin, resourceType and assetLifecycle aggregation buckets even without an aggregationSpec; add one aggregation (shape [{name:'agg', attributeNames:['core.classType']}], at most one, 20 buckets) for classType counts. Buckets are complete at any size and total_matches is accurate for size >= 1, so use size=1 for a census, never size=0; cap size at 20 (probe 5, discovery 10). Read buckets before the next call: a small purpose-named bucket signals curated content, a large generic one staging noise. This is the MCP surface; the data360 REST search returns empty aggregations ([L-CDGC-158](../cdgc/L-CDGC-158.md)).

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
