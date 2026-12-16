---
type: "IDMC Lesson"
title: "Operational Insights export is GraphQL on /active-bpel/opsanalytics-das/metrics"
description: "`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/opsanalytics-das/metrics?query={processJobReport(start:\"<YYYY-MM-DDTHH:mm:ssZ>\",end:\"<...Z>\"){time processName endpoint env originContext status execution…"
tags: ["cai", "overturned", "400", "404"]
x-idmc-id: "L-CAI-049"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Operational Insights export is GraphQL on /active-bpel/opsanalytics-das/metrics

`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/opsanalytics-das/metrics?query={processJobReport(start:"<YYYY-MM-DDTHH:mm:ssZ>",end:"<...Z>"){time processName endpoint env originContext status executionCount executionTime averageExecutionTime}}` exports CAI job data (up to 13 months; optional `env`, `status` Completed or Faulted); `processRunsByNameEnv(start:"YYYY-MM-DD",end:"YYYY-MM-DD")` returns aggregates by process and environment (up to one month). Documented headers: `Authorization: Bearer <session_id>`, `Content-Type: application/json`, and `Accept: text/csv` for CSV (omit it for JSON). One active request per org, no pagination, UTC timestamps; the full schema is in Informatica KB article 000259754. A 400 on a malformed query proves the endpoint parses input; `/public/core/v3/operationalInsights` is 404 (wrong plane). Supersedes [L-CAI-105](../cai/L-CAI-105.md). Newer evidence: [L-CAI-159](../cai/L-CAI-159.md).

# Evidence

400 on a malformed query (2026-07-25); Operational Insights guide pp.70-75 [disputed 2026-11-03 by L-CAI-159: the export answered 401 with Authorization: Bearer and 200 with the IDS-SESSION-ID header][^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-105](../cai/L-CAI-105.md)
