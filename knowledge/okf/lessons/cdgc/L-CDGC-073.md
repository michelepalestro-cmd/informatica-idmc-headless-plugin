---
type: "IDMC Lesson"
title: "Search the catalog: POST data360/search/api/v1/search with an Elasticsearch body"
description: "`POST https://idmc-api.<domain>.informaticacloud.com/data360/search/api/v1/search` (optionally `?knowledgeQuery=*&segments=all`) with Bearer JWT, `X-INFA-ORG-ID`, `IDS-SESSION-ID` and `X-INFA-SEARCH-LANGUAGE: elasticsea…"
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-073"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Search the catalog: POST data360/search/api/v1/search with an Elasticsearch body

`POST https://idmc-api.<domain>.informaticacloud.com/data360/search/api/v1/search` (optionally `?knowledgeQuery=*&segments=all`) with Bearer JWT, `X-INFA-ORG-ID`, `IDS-SESSION-ID` and `X-INFA-SEARCH-LANGUAGE: elasticsearch`; the body is raw Elasticsearch DSL, e.g. `{"from":0,"size":200,"query":{"term":{"core.classType":"com.infa.ccgf.models.governance.BusinessTerm"}}}`, `{"query":{"terms":{"core.externalId":["<id>"]}}}` or `{"query":{"match_all":{}}}`. Results are in `hits.hits[].sourceAsMap` (`core.identity`, `core.externalId`, `core.name`, `core.location`, `core.description`) with `hits.total.value`, which caps at 10000 with `relation: "gte"`. GET is 405.

# Evidence

200 with real hits from 2026-06-28 to 2026-09-29 (e.g. 369 table hits for one term; 10000+ for match_all)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-122](../cdgc/L-CDGC-122.md)
