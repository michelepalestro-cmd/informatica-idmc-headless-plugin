---
type: "IDMC Lesson"
title: "List executable catalog sources: GET /data360/executable/v1/catalogsources"
description: "`GET https://cdgc-api.<domain>.informaticacloud.com/data360/executable/v1/catalogsources` returns `{\"catalogSources\":[...]}` with the executable ids that `POST /data360/executable/v1/catalogsource/<id>` expects."
tags: ["cdgc", "route", "404"]
x-idmc-id: "L-CDGC-245"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# List executable catalog sources: GET /data360/executable/v1/catalogsources

`GET https://cdgc-api.<domain>.informaticacloud.com/data360/executable/v1/catalogsources` returns `{"catalogSources":[...]}` with the executable ids that `POST /data360/executable/v1/catalogsource/<id>` expects. The code comments say `/data360/config/v1/catalogsources`, `/data360/observable/v1/catalogsources` and `/data360/config/v1/datasources` return 404 on current pods.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
