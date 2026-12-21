---
type: "IDMC Lesson"
title: "Download a CDGC metamodel or its bulk-import template from ccgf-modelv2"
description: "GET https://cdgc-api.<domain>.informaticacloud.com/ccgf-modelv2/api/v2/models/<packageName>/export?packageName=<packageName> returns the metamodel JSON."
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-271"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Download a CDGC metamodel or its bulk-import template from ccgf-modelv2

GET https://cdgc-api.<domain>.informaticacloud.com/ccgf-modelv2/api/v2/models/<packageName>/export?packageName=<packageName> returns the metamodel JSON. POST .../ccgf-modelv2/api/v2/models/export?packageName=<packageName>&format=csv with {"packageName":...,"format":"csv"} returns a metadata-template zip for custom sources. GET .../ccgf-modelv2/api/v2/models/customAttributes lists custom attribute definitions.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
