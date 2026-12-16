---
type: "IDMC Lesson"
title: "Marketplace ratings, stakeholders, comments and consumer chat are UI-only"
description: "`POST` or `PUT /data360/marketplace/api/v1/dataAssets/<id>/ratings` returns 405, the stakeholder and comment sub-resources return 405, and consumer chat has no REST."
tags: ["cdgc", "wall"]
x-idmc-id: "L-CDGC-098"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Marketplace ratings, stakeholders, comments and consumer chat are UI-only

`POST` or `PUT /data360/marketplace/api/v1/dataAssets/<id>/ratings` returns 405, the stakeholder and comment sub-resources return 405, and consumer chat has no REST. `PUT /dataCollections/<id>` with stakeholder ids echoes 200 without persisting. The split is by design: producer and publish APIs are REST, consumer collaboration is UI.

# Evidence

405s; re-GET showed no stakeholders after the echo-only 200[^evidence]

[^evidence]: Field evidence
