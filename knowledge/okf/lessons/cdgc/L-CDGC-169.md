---
type: "IDMC Lesson"
title: "Paging data360 search with from/size and no sort drops assets silently: sort on core.identity"
description: "`POST https://idmc-api.<domain>.informaticacloud.com/data360/search/api/v1/search` paged with `from`/`size` and no `sort` returns overlapping pages: two consecutive full reads of one catalog source returned 882 and 970…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-169"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Paging data360 search with from/size and no sort drops assets silently: sort on core.identity

`POST https://idmc-api.<domain>.informaticacloud.com/data360/search/api/v1/search` paged with `from`/`size` and no `sort` returns overlapping pages: two consecutive full reads of one catalog source returned 882 and 970 of its tables, views and columns, so lookups by name failed at random (a link script reported existing assets as missing). Add `"sort": [{"core.identity": {"order": "asc"}}]` and filter on `core.origin` + `elementType` OBJECT instead of a wildcard on `core.externalId` (which also matches relationship documents): the read became complete and repeatable (1,311 fetched, 1,311 unique). A sort on `core.externalId` returned no hits at all.

# Evidence

882 vs 970 assets on unsorted reads; 1,311/1,311 unique with the sort, twice in a row; 0 hits with an externalId sort[^evidence]

[^evidence]: Field evidence
