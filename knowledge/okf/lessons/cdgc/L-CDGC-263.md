---
type: "IDMC Lesson"
title: "Upload external DQ scores to catalog rule occurrences: CSV runs import replaces publishScore"
description: "Since an April 2026 change, POST .../data-quality/v1/rule-occurrences/runs with a multipart CSV (max 10 MB; columns Reference ID, Score 0-100, Total Rows, Failed Rows, Scanned Time yyyy-MM-dd'T'HH:mm:ss.SSS'Z', Exceptio…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-263"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Upload external DQ scores to catalog rule occurrences: CSV runs import replaces publishScore

Since an April 2026 change, POST .../data-quality/v1/rule-occurrences/runs with a multipart CSV (max 10 MB; columns Reference ID, Score 0-100, Total Rows, Failed Rows, Scanned Time yyyy-MM-dd'T'HH:mm:ss.SSS'Z', Exception File Path) starts an async job (jobId, jobUri). It replaces PATCH .../ccgf-ruleautomation/api/v1/dataQuality/publishScore?refBy=INTERNAL with {"scores":[{"assetId":...,"dqscore":{"facts":{"com.infa.ccgf.models.governance.value":94,...totalCount, exception, scannedTime}}}]} plus IDS-SESSION-ID, said to be supported until July 2026. Read history with GET .../data360/data-quality/v1/rule-occurrences/<id>/runs?scheme=INTERNAL&limit=100&sort=timestamp:DESC&filter=timestamp:GE:(<iso>). The two paths differ in their data360 prefix; verify before relying on them.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
