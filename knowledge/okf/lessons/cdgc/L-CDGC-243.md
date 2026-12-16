---
type: "IDMC Lesson"
title: "Push externally computed DQ scores onto an existing rule occurrence: PATCH ccgf-ruleautomation publishScore"
description: "`PATCH https://cdgc-api.<domain>.informaticacloud.com/ccgf-ruleautomation/api/v1/dataQuality/publishScore?refBy=INTERNAL` (Bearer JWT plus session) with `{\"scores\":[{\"assetId\":\"<ruleOccurrenceId>\",\"dqscore\":{\"facts\":{\"c…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-243"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Push externally computed DQ scores onto an existing rule occurrence: PATCH ccgf-ruleautomation publishScore

`PATCH https://cdgc-api.<domain>.informaticacloud.com/ccgf-ruleautomation/api/v1/dataQuality/publishScore?refBy=INTERNAL` (Bearer JWT plus session) with `{"scores":[{"assetId":"<ruleOccurrenceId>","dqscore":{"facts":{"com.infa.ccgf.models.governance.value":95,"...totalCount":10000,"...exception":500,"...scannedTime":"2026-01-01T00:00:00Z"}}}]}` updates the score of an existing RuleInstance. It does not create one: use the contentv2 publish for that. Two other forms appear in other servers, both unverified: `POST /data360/content/v1/assets/dqscores` (the same array without the wrapper) and a CSV multipart `POST <host>/data-quality/v1/rule-occurrences/runs` (columns Reference ID, Score, Total Rows, Failed Rows, Scanned Time, Exception File Path). Refines [L-CDGC-166](../cdgc/L-CDGC-166.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
