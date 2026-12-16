---
type: "IDMC Lesson"
title: "asset/v1/update changes access, Run On, tracing and connection secrets (documented, untested)"
description: "`PUT <baseApiUrl>/active-bpel/asset/v1/update?assetType=Process` with `Content-Type` and `Accept` `application/json` and `INFA-SESSION-ID`, body `{\"processes\":[{\"guid\":{\"$t\":\"<guid>\"},\"deployment\":[{\"key\":{\"$t\":\"Run On\"…"
tags: ["cai", "route"]
x-idmc-id: "L-CAI-015"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# asset/v1/update changes access, Run On, tracing and connection secrets (documented, untested)

`PUT <baseApiUrl>/active-bpel/asset/v1/update?assetType=Process` with `Content-Type` and `Accept` `application/json` and `INFA-SESSION-ID`, body `{"processes":[{"guid":{"$t":"<guid>"},"deployment":[{"key":{"$t":"Run On"},"value":{"$t":"cloud server"}}]}]}`, updates Allowed Users/Groups or Allow anonymous access (one or the other), API Gateway authorization, Run On and Tracing Level (None, Terse, Normal, Verbose); success is `{"status":{"$t":"SUCCESS"}}`. With `assetType=AppConnection` it sets sensitive attribute values, after which the connection must be republished. Needs the Admin, Deployer, Designer or Operator role. Never exercised here, so the host (base URL or `-cai`) is unconfirmed.

# Evidence

documented only: Design guide pp.210-212 and 415-418 [doc][^evidence]

[^evidence]: Field evidence
