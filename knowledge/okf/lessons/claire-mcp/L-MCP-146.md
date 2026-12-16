---
type: "IDMC Lesson"
title: "Resolve fiscal periods from the catalog: column glossary, then a Published term search, else FISCAL_TERM_MISSING"
description: "Never interpret 'Q2', 'last quarter' or 'FY' from calendar knowledge."
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-146"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Resolve fiscal periods from the catalog: column glossary, then a Published term search, else FISCAL_TERM_MISSING

Never interpret 'Q2', 'last quarter' or 'FY' from calendar knowledge. First read get_asset_details(segments=[glossary]) on the date column; failing that, search_assets(query='fiscal quarter', filterSpec={classType:['com.infa.ccgf.models.governance.BusinessTerm'], assetLifecycle:['Published']}) and flag the missing column link as TERM_NOT_WIRED; if neither exists, report FISCAL_TERM_MISSING and ask the steward for the period boundary. Also grain-check the candidate: TOTAL_*, LIFETIME_* and *_TO_DATE are cumulative, L7D/L30D/L90D_* are trailing windows (L90D is not 'last quarter'), *_DATE / DATE_KEY columns can answer any period; otherwise report GRAIN_MISMATCH.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
