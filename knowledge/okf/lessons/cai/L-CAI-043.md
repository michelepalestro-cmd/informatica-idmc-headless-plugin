---
type: "IDMC Lesson"
title: "List process instances and read a run's status with restadmin"
description: "`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/restadmin/processes` returns `{\"process\":[...]}` (200 live; the `/active-bpel/services/restadmin` variant returned 403)."
tags: ["cai", "route"]
x-idmc-id: "L-CAI-043"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# List process instances and read a run's status with restadmin

`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/restadmin/processes` returns `{"process":[...]}` (200 live; the `/active-bpel/services/restadmin` variant returned 403). The Monitor guide describes these as process instances (runs), with filters `processState` (SUSPENDED, COMPLETED, RUNNING, COMPENSATABLE, FAULTED), `processName`, `processGroup`, `hideSystem`, `hidePublicTenant`, `processId`, `advancedQuery=getProcessProperty(...)`, and paging with `listStart` + `maxReturn` (default page size 20); `?processId=<runId>` returns one run. An empty list therefore does not show that nothing is deployed: use `GET /active-bpel/rt` for deployed services. The guide documents `IDS-SESSION-ID` for these calls.

# Evidence

200 {process:[]} versus 403 on the services variant (2026-09-22); 200 live on two pods (2026-07-25); Monitor guide pp.101-104[^evidence]

[^evidence]: Field evidence
