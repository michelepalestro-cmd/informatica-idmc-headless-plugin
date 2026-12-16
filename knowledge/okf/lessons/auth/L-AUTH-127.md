---
type: "IDMC Lesson"
title: "REST rules: no session header on login/register, @type only on v2 JSON, POST is full-replace unless partial mode"
description: "Vendor rules: do not send icSessionId or INFA-SESSION-ID on login and register calls; resources and attributes are case-sensitive; JSON is the default when Content-Type/Accept are absent (v2 also takes XML, whose lists…"
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-127"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# REST rules: no session header on login/register, @type only on v2 JSON, POST is full-replace unless partial mode

Vendor rules: do not send icSessionId or INFA-SESSION-ID on login and register calls; resources and attributes are case-sensitive; JSON is the default when Content-Type/Accept are absent (v2 also takes XML, whose lists come wrapped in <root>). `@type` may be used in v2 JSON bodies but must not appear in v3 bodies. v2 POST updates are full mode: omitted fields are reset unless the resource supports JSON partial mode (few do). Do not log out while requests on that session are still executing.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
