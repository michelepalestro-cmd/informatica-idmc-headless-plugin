---
type: "IDMC Lesson"
title: "data360 search stops at 10,000 hits and ignores aggregations: take a class census on ccgf-searchv2"
description: "`POST https://idmc-api.<domain>.informaticacloud.com/data360/search/api/v1/search` returns at most 10,000 hits (`total.relation: gte`) and an empty `aggregations` object for a terms aggregation."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-158"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# data360 search stops at 10,000 hits and ignores aggregations: take a class census on ccgf-searchv2

`POST https://idmc-api.<domain>.informaticacloud.com/data360/search/api/v1/search` returns at most 10,000 hits (`total.relation: gte`) and an empty `aggregations` object for a terms aggregation. A paged 'list everything' therefore truncates silently: one census missed 25 glossary terms. The index also returns relationship documents (`elementType: RELATIONSHIP`, no `core.classType`), so filter on `elementType` = `OBJECT`. For counts by class, run the aggregation on `https://cdgc-api.<domain>.informaticacloud.com/ccgf-searchv2/api/v1/search`; it returned the full census (84 classes).

# Evidence

a 10,000-row cap and empty aggregations on data360; ccgf-searchv2 aggregation returned 84 classes[^evidence]

[^evidence]: Field evidence
