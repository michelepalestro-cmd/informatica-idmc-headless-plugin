---
type: "IDMC Lesson"
title: "ccgf-searchv2 accepts only a subset of Elasticsearch queries"
description: "`POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-searchv2/api/v1/search` with `x-infa-search-language: elasticsearch` worked for read-back checks, but only with `multi_match`, `term`, `match_all` and `bool` (pl…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-081"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ccgf-searchv2 accepts only a subset of Elasticsearch queries

`POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-searchv2/api/v1/search` with `x-infa-search-language: elasticsearch` worked for read-back checks, but only with `multi_match`, `term`, `match_all` and `bool` (plus `aggs`), not `query_string`, `wildcard` or `match`. Prefer `data360/search/api/v1/search` ([L-CDGC-073](../cdgc/L-CDGC-073.md)).

# Evidence

Read-back verification runs[^evidence]

[^evidence]: Field evidence
