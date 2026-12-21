---
type: "IDMC Lesson"
title: "A catalog source PUT still needs id in the body, and its read-back reorders the capabilities: diff by capabilityName"
description: "`PUT https://cdgc-api.<domain>.informaticacloud.com/ccgf-catalog-source-management/api/v1/datasources/<id>` (multipart part `dataSource`) again answered 400 'dataSource id in request path and body do not match' when the…"
tags: ["cdgc", "gotcha", "400"]
x-idmc-id: "L-CDGC-212"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A catalog source PUT still needs id in the body, and its read-back reorders the capabilities: diff by capabilityName

`PUT https://cdgc-api.<domain>.informaticacloud.com/ccgf-catalog-source-management/api/v1/datasources/<id>` (multipart part `dataSource`) again answered 400 'dataSource id in request path and body do not match' when the JSON omitted `id` ([L-CDGC-163](../cdgc/L-CDGC-163.md)), so a script that strips read-only fields before the PUT must keep `id`. The GET after a successful PUT returns the `capabilities` and `typeCapabilities` arrays in a different order from the body sent, so a read-back diff by array index reports capabilities as changed that are not. Key both arrays by `capabilityName` before comparing. The Script Library's `idmc_cdgc.py source-update` keeps `id` and sorts both arrays by `capabilityName` before its diffs since 2026-10-19.

# Evidence

multipart PUT without id 400 'dataSource id in request path and body do not match', with id 200; the GET after the PUT listed capabilities and typeCapabilities in a different order from the body sent (2026-10-19)[^evidence]

[^evidence]: Field evidence
