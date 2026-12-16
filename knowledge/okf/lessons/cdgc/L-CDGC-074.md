---
type: "IDMC Lesson"
title: "data360/search/v1/assets works once knowledgeQuery and segments are sent"
description: "`POST https://idmc-api.<domain>.informaticacloud.com/data360/search/v1/assets?knowledgeQuery=<query or *>&segments=all` (or a list such as `summary,systemAttributes,dataClassification`) with body `{\"from\":0,\"size\":<n>}`…"
tags: ["cdgc", "overturned", "400"]
x-idmc-id: "L-CDGC-074"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# data360/search/v1/assets works once knowledgeQuery and segments are sent

`POST https://idmc-api.<domain>.informaticacloud.com/data360/search/v1/assets?knowledgeQuery=<query or *>&segments=all` (or a list such as `summary,systemAttributes,dataClassification`) with body `{"from":0,"size":<n>}` returns `hits[]`, each with `core.identity`, `summary`, and `systemAttributes` (`core.classType`, `core.origin` = the catalog source id). The total is a quick harvest check. The July 2026 "400 MissingServletRequestParameter forever" on this path was the missing `knowledgeQuery` query parameter. For exact filters prefer the Elasticsearch endpoint ([L-CDGC-073](../cdgc/L-CDGC-073.md)).

# Evidence

5,089 cataloged assets returned (2026-09-24); coverage probes (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-123](../cdgc/L-CDGC-123.md)
