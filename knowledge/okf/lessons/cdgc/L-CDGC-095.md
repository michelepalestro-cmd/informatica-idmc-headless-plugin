---
type: "IDMC Lesson"
title: "Provisioning reads on cdgc-api give the template, format and method ids"
description: "`GET https://cdgc-api.<domain>.informaticacloud.com/cdmp-marketplace/api/v1/provisioning/deliveryTemplates` (also `deliveryFormats` and `deliveryMethods`) returns `objects[]` with the UUIDs that delivery targets and ord…"
tags: ["cdgc", "route", "500"]
x-idmc-id: "L-CDGC-095"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-10"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Provisioning reads on cdgc-api give the template, format and method ids

`GET https://cdgc-api.<domain>.informaticacloud.com/cdmp-marketplace/api/v1/provisioning/deliveryTemplates` (also `deliveryFormats` and `deliveryMethods`) returns `objects[]` with the UUIDs that delivery targets and orders need; the routes were found by browser network capture. The bare `/provisioning` returns 500 (wrong request shape, not an absent service) on both cdgc-api and idmc-api.

# Evidence

200 with live objects on two dates[^evidence]

[^evidence]: Field evidence
