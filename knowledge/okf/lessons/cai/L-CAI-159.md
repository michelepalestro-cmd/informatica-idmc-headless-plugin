---
type: "IDMC Lesson"
title: "The Operational Insights GraphQL export answers 200 with the IDS-SESSION-ID header; the documented Authorization: Bearer <session> gets 401"
description: "`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/opsanalytics-das/metrics?query={processJobReport(start:\"<YYYY-MM-DDTHH:mm:ssZ>\",end:\"<...Z>\"){time processName env status executionCount averageExecutionT…"
tags: ["cai", "overturned", "400", "401"]
x-idmc-id: "L-CAI-159"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Operational Insights GraphQL export answers 200 with the IDS-SESSION-ID header; the documented Authorization: Bearer <session> gets 401

`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/opsanalytics-das/metrics?query={processJobReport(start:"<YYYY-MM-DDTHH:mm:ssZ>",end:"<...Z>"){time processName env status executionCount averageExecutionTime}}` with header `IDS-SESSION-ID: <session id>` returned 200 and `data.processJobReport[]`, one row per day, process, environment and status (env is '<agentId>_<agentName>' for an agent or '_Cloud_' for the cloud runtime). The same request with `Authorization: Bearer <session id>`, the header the guide documents, returned 401 'Unauthorized'. [L-CAI-049](../cai/L-CAI-049.md) had only a 400 on a malformed query and the documented header; use IDS-SESSION-ID. Refines [L-CAI-049](../cai/L-CAI-049.md).

# Evidence

200 with 237 daily rows for one month with IDS-SESSION-ID; 401 with Bearer on the same query (2026-11-01)[^evidence]

[^evidence]: Field evidence
