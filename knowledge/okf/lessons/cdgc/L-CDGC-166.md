---
type: "IDMC Lesson"
title: "A catalog Data Quality run scores each rule occurrence on the RuleInstance itself: value, totalCount, exception"
description: "`POST https://idmc-api.<domain>.informaticacloud.com/data360/executable/v1/catalogsource/<id>` with `capabilityNames: ['Data Quality']` on a relational source that has rule occurrences runs a Rule Profiling Task and a B…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-166"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A catalog Data Quality run scores each rule occurrence on the RuleInstance itself: value, totalCount, exception

`POST https://idmc-api.<domain>.informaticacloud.com/data360/executable/v1/catalogsource/<id>` with `capabilityNames: ['Data Quality']` on a relational source that has rule occurrences runs a Rule Profiling Task and a Batch Profiling Task on the Secure Agent (about 15 min for ten occurrences on five small tables). Afterwards each RuleInstance carries `com.infa.ccgf.models.governance.value` (the score in percent), `totalCount` (rows checked), `exception` (rows that failed) and `scannedTime` (epoch ms) in its selfAttributes: `GET https://idmc-api.<domain>.informaticacloud.com/data360/search/v1/assets/<internal id>?scheme=internal&segments=selfAttributes`. Occurrences created over REST ([L-CDGC-161](../cdgc/L-CDGC-161.md)) score like ones made in the UI. Scoring curated tables whose loads already reject bad rows gives 100 everywhere; score the raw layer too to show what the rules caught.

# Evidence

one 884 s run; ten occurrences read back with value 100.0, totalCount 1 to 72, exception 0[^evidence]

[^evidence]: Field evidence
