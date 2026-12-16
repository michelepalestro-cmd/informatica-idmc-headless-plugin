---
type: "IDMC Lesson"
title: "data360 search takes term, bool, wildcard and exists queries; match and match_phrase answer 400"
description: "On `POST https://idmc-api.<domain>.informaticacloud.com/data360/search/api/v1/search` an Elasticsearch `term`, `bool`, `wildcard` or `exists` query works, while `match` and `match_phrase` return 400."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-165"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# data360 search takes term, bool, wildcard and exists queries; match and match_phrase answer 400

On `POST https://idmc-api.<domain>.informaticacloud.com/data360/search/api/v1/search` an Elasticsearch `term`, `bool`, `wildcard` or `exists` query works, while `match` and `match_phrase` return 400. To find a glossary term by name, query its class (`core.classType` = `com.infa.ccgf.models.governance.BusinessTerm`) and compare `core.name` client-side. Term names are not unique across domains: an idempotent create must match the name AND the parent domain (the domain's identity inside the term's `core.location`), or it reuses another domain's term.

# Evidence

400 for match and match_phrase; a name-only lookup returned another domain's term of the same name[^evidence]

[^evidence]: Field evidence
