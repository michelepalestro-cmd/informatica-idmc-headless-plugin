---
type: "IDMC Lesson"
title: "CDGC audit history API: /data360/audit/v1/assets[/<id>]/events with repeated filter params"
description: "`GET /data360/audit/v1/assets/<id>/events` and `GET /data360/audit/v1/assets/events` take `scheme=INTERNAL|EXTERNAL`, `hierarchyOptions=EXCLUDE_HIERARCHY|INCLUDE_HIERARCHY|INCLUDE_ALL_CHILDREN`, `offset`, `limit`, `sort…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-241"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDGC audit history API: /data360/audit/v1/assets[/<id>]/events with repeated filter params

`GET /data360/audit/v1/assets/<id>/events` and `GET /data360/audit/v1/assets/events` take `scheme=INTERNAL|EXTERNAL`, `hierarchyOptions=EXCLUDE_HIERARCHY|INCLUDE_HIERARCHY|INCLUDE_ALL_CHILDREN`, `offset`, `limit`, `sort=timestamp:DESC` and one or more `filter=` params (repeat the key, do not join them): `timestamp:GE:(2026-01-01T00:00:00Z)`, `changedAttributes:IN:(core.certification)`, `assetType:IN:(com.infa.ccgf.models.governance.BusinessTerm)`, `eventType:IN:(CURATION)`, `id:IN:(GLOS-001,GLOS-002)`. Use it for 'who changed this term or certification' and scan or curation history. A bulk events query, or a per-asset filter on `action:IN:(UPDATE)`, can return 0 with no error: confirm with an unfiltered per-asset read before concluding nothing changed.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
