---
type: "IDMC Lesson"
title: "List executables on the executable plane"
description: "`GET` (and `POST`) `https://idmc-api.<domain>.informaticacloud.com/data360/executable/v1/executables?type=<type>` returns the executables list (200) with the identity headers."
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-106"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# List executables on the executable plane

`GET` (and `POST`) `https://idmc-api.<domain>.informaticacloud.com/data360/executable/v1/executables?type=<type>` returns the executables list (200) with the identity headers. The accepted `type` values are not recorded; PUT, PATCH and DELETE are untested.

# Evidence

200 live[^evidence]

[^evidence]: Field evidence
