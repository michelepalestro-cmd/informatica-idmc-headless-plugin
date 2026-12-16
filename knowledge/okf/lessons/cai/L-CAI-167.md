---
type: "IDMC Lesson"
title: "CAI asset API without Accept: application/vnd.api+json answers 500 RESTEASY003635"
description: "Calls to `/active-bpel/asset/v1/publish|unpublish` that send `Content-Type: application/vnd.api+json` but leave `Accept` at a default fail with HTTP 500 `{\"errors\":[{\"code\":\"INTERNAL_ERROR\",\"detail\":\" javax.ws.rs.NotAcc…"
tags: ["cai", "error", "500", "HTTP 500"]
x-idmc-id: "L-CAI-167"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI asset API without Accept: application/vnd.api+json answers 500 RESTEASY003635

Calls to `/active-bpel/asset/v1/publish|unpublish` that send `Content-Type: application/vnd.api+json` but leave `Accept` at a default fail with HTTP 500 `{"errors":[{"code":"INTERNAL_ERROR","detail":" javax.ws.rs.NotAcceptableException:RESTEASY003635: No match for accept header"}]}`. A 500 here is a client header problem, not a server outage: set both `Content-Type` and `Accept` to `application/vnd.api+json`. Refines [L-CAI-001](../cai/L-CAI-001.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
