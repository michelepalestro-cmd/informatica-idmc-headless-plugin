---
type: "IDMC Lesson"
title: "A verb census is a dated snapshot: PUT is proven on runtime-environment selections"
description: "`PUT /runtime/api/v2/runtimeEnvironment/<reId>/selections/ui` on the pod host with `IDS-SESSION-ID` (the v2 session) works, so \"no PUT anywhere in IDMC\" is false."
tags: ["claude-method", "overturned"]
x-idmc-id: "L-METHOD-032"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A verb census is a dated snapshot: PUT is proven on runtime-environment selections

`PUT /runtime/api/v2/runtimeEnvironment/<reId>/selections/ui` on the pod host with `IDS-SESSION-ID` (the v2 session) works, so "no PUT anywhere in IDMC" is false. The practical idiom still holds for most resources: on the v2 plane `POST /api/v2/<resource>/{id}` with the full GET body is the update; elsewhere DELETE and re-POST; any documented PUT or PATCH stays unproven until a live call succeeds. Treat every verb census as dated: DELETEs on six v2 resources, FRS deletes and v3 user deletes were also proven after the July count.

# Evidence

Service and connector selections changed and read back over PUT; July census had counted PUT 0 proven / 14 documented / 12 rejected / 140 untested[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-METHOD-096](../claude-method/L-METHOD-096.md)
