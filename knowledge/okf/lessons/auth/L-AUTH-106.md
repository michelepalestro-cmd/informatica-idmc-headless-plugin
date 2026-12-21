---
type: "IDMC Lesson"
title: "GET /public/core/v3/privileges hides disabled and unlicensed privileges unless q=status==All"
description: "`GET /public/core/v3/privileges` returns only the privileges the org can currently use."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-106"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# GET /public/core/v3/privileges hides disabled and unlicensed privileges unless q=status==All

`GET /public/core/v3/privileges` returns only the privileges the org can currently use. `?q=status==All` adds the Disabled (expired licence) and Unassigned (never licensed) ones. Each item has `id`, `name`, `description`, `service` and `status` (Enabled, Disabled, Unassigned, Default). Use the default list when you judge whether a feature is licensed, and the All list when you map privilege names to ids for role definitions that must also work in a differently licensed org. Refines [L-AUTH-090](../auth/L-AUTH-090.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
