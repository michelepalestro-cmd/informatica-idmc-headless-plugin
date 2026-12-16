---
type: "IDMC Lesson"
title: "Start or stop one Secure Agent service with POST /public/core/v3/agent/service, keyed by the agent's federatedId"
description: "`POST https://<pod>.<domain>.informaticacloud.com/saas/public/core/v3/agent/service` with header `INFA-SESSION-ID` and body `{\"agentId\":\"<agent federatedId>\",\"serviceName\":\"<service display name, e.g."
tags: ["agent", "route"]
x-idmc-id: "L-AGENT-124"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Start or stop one Secure Agent service with POST /public/core/v3/agent/service, keyed by the agent's federatedId

`POST https://<pod>.<domain>.informaticacloud.com/saas/public/core/v3/agent/service` with header `INFA-SESSION-ID` and body `{"agentId":"<agent federatedId>","serviceName":"<service display name, e.g. Data Integration Server>","serviceAction":"start"|"stop"}` starts or stops one engine on one agent (verified live both ways). `agentId` must be the agent's 22-character `federatedId` from `GET /api/v2/agent`; the v2 agent id is rejected with `AgentServiceV3APIError_003` 'Invalid agent'. Renaming or dropping any of the three fields returns `V3API_007`, and the older guess `/public/core/v3/agent/<id>/services` is 404. This is a different route from the v2 `POST /api/v2/agent/service` the KB records as a router artifact; it controls running engines only, it does not enable services (that stays the selections PUT). A second client uses the same route and body.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
