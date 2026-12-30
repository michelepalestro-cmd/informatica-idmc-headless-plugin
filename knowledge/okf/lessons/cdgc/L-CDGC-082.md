---
type: "IDMC Lesson"
title: "Census DQ rule instances in the catalog; rule occurrences had no create API"
description: "`POST .../data360/search/api/v1/search` with `{\"query\":{\"term\":{\"core.classType\":\"com.infa.ccgf.models.governance.RuleInstance\"}},\"size\":200}` lists rule instances; scores appear only on instances whose occurrence actua…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-082"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
status: "deprecated"
superseded_by: "/lessons/cdgc/L-CDGC-144.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Census DQ rule instances in the catalog; rule occurrences had no create API

`POST .../data360/search/api/v1/search` with `{"query":{"term":{"core.classType":"com.infa.ccgf.models.governance.RuleInstance"}},"size":200}` lists rule instances; scores appear only on instances whose occurrence actually ran. The CDGC rule occurrence (the scoring bind) could only be created in the CDGC DQ wizard, reading scores meant scraping the asset's Score tab, and six identical occurrences once scored 1 of 6. Build scorecards on the Data Profiling service instead (DQ folder). Was believed 2026-07-09; overturned by [L-CDGC-144](../cdgc/L-CDGC-144.md).

# Evidence

8 rule instances, 1 scored; MCC job error text[^evidence]

[^evidence]: Field evidence
