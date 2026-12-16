---
type: "IDMC Lesson"
title: "Schedule processes natively with the restadmin scheduler"
description: "`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/restadmin/scheduler/schedules/?tenantContextId=<orgIdV3>` (header `INFA-SESSION-ID`) returns `{\"schedulerInitialized\":true,\"scheduledItems\":...}`."
tags: ["cai", "overturned"]
x-idmc-id: "L-CAI-045"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Schedule processes natively with the restadmin scheduler

`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/restadmin/scheduler/schedules/?tenantContextId=<orgIdV3>` (header `INFA-SESSION-ID`) returns `{"schedulerInitialized":true,"scheduledItems":...}`. Create with `POST` to `.../scheduler/schedules` and `{"tenantContextId":"<orgIdV3>","name":"<n>","ipdService":true,"once":null,"intraday":{"executeEvery":{"value":30,"interval":"MINUTES"},"onlyBetween":null},"daily":null,"weekly":null,"monthly":null,"runOptions":"SKIP","serviceName":"<process API name>","inputDocument":null}` (204); update with `PUT` carrying `scheduleId`; delete with `DELETE` and `{"scheduleId":[<id>, ...]}` (one invalid id and nothing is deleted). `ipdService:true` is for Process Designer processes; BPEL services use `false` plus a SOAP `inputDocument`. The scheduler only fires the process: record run evidence inside the process. Supersedes [L-CAI-104](../cai/L-CAI-104.md).

# Evidence

GET 200 with schedulerInitialized true (2026-07-09); create, update and delete documented (Monitor guide pp.62-67)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-104](../cai/L-CAI-104.md)
