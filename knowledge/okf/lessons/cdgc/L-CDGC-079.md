---
type: "IDMC Lesson"
title: "'classType filter ignored': a filter parameter was, but an ES term query on core.classType filters"
description: "A third-party tool fleet reported that its `classType` filter parameter is accepted and has no effect, which returns plausible wrong results; the outcome of a `filterSpec` body probe on `search/v1/assets` is not recorde…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-079"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'classType filter ignored': a filter parameter was, but an ES term query on core.classType filters

A third-party tool fleet reported that its `classType` filter parameter is accepted and has no effect, which returns plausible wrong results; the outcome of a `filterSpec` body probe on `search/v1/assets` is not recorded. In contrast, an ES `term` query on `core.classType` inside the `search/api/v1/search` body returned only that class (a RuleInstance census; BusinessTerm, Domain and DataElementClassification lookups). Use the ES term query, and still check `core.classType` on each hit.

# Evidence

RuleInstance census returned 8 rule instances (2026-07-09); class lookups drove two glossary rebuilds (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
