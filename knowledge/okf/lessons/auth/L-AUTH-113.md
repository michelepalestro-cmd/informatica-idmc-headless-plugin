---
type: "IDMC Lesson"
title: "Two error envelopes: v2 {@type:error,code,description,statusCode} vs v3 {error:{code,message,requestId,details}}"
description: "v2 routes return errors such as `{\"@type\":\"error\",\"code\":\"UI_10000\",\"description\":\"...\",\"statusCode\":403}`."
tags: ["auth", "fact", "IDS_085", "UI_10000"]
x-idmc-id: "L-AUTH-113"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Two error envelopes: v2 {@type:error,code,description,statusCode} vs v3 {error:{code,message,requestId,details}}

v2 routes return errors such as `{"@type":"error","code":"UI_10000","description":"...","statusCode":403}`. v3 routes return `{"error":{"code":"IDS_085","message":"...","requestId":"<id>","details":[...]}}`. Parse both shapes in one error handler, and log `requestId` for support tickets.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
