---
type: "IDMC Lesson"
title: "data360 search/v1/assets: filterSpec simple filters, and cursor paging past 10,000"
description: "Community clients page POST .../data360/search/v1/assets?knowledgeQuery=*&segments=summary with {\"from\":<n>,\"size\":100,\"filterSpec\":[{\"type\":\"simple\",\"attribute\":\"core.classType\",\"values\":[\"<class>\"]}]} and get class-fi…"
tags: ["cdgc", "fact"]
x-idmc-id: "L-CDGC-264"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# data360 search/v1/assets: filterSpec simple filters, and cursor paging past 10,000

Community clients page POST .../data360/search/v1/assets?knowledgeQuery=*&segments=summary with {"from":<n>,"size":100,"filterSpec":[{"type":"simple","attribute":"core.classType","values":["<class>"]}]} and get class-filtered hits; a 'dsl' filter type ({"type":"dsl","expr":"core.classType <class>"}) is also used. To pass the 10,000-hit window, sort on a unique attribute with rankingSpec.scoringSpec [{"type":"simple","attribute":"core.identity","order":"asc"}] and send the last hit's sort values as "after". Check core.classType on each hit anyway. Refines [L-CDGC-079](../cdgc/L-CDGC-079.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
