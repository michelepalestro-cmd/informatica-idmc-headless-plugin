---
type: "IDMC Lesson"
title: "Accept: application/json on the asset/v1 routes returns 500 NotAcceptable"
description: "The asset/v1 publish family needs both `Accept` and `Content-Type` set to `application/vnd.api+json`."
tags: ["cai", "error", "500"]
x-idmc-id: "L-CAI-005"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Accept: application/json on the asset/v1 routes returns 500 NotAcceptable

The asset/v1 publish family needs both `Accept` and `Content-Type` set to `application/vnd.api+json`. With `Accept: application/json` the call returns 500 NotAcceptable, which looks like a server fault but is content negotiation.

# Evidence

500 NotAcceptable versus 202 on the same body (first seen 2026-09-09, re-confirmed 2026-09-22)[^evidence]

[^evidence]: Field evidence
