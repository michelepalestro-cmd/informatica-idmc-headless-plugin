---
type: "IDMC Lesson"
title: "Business-entity write paths: create with sourceSystem and sourcePKey, patch and delete by business id with sourceSystem"
description: "Create: `POST /business-entity/public/api/v1/entity/<be>?sourceSystem=<src>&sourcePKey=<pk>`."
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-094"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Business-entity write paths: create with sourceSystem and sourcePKey, patch and delete by business id with sourceSystem

Create: `POST /business-entity/public/api/v1/entity/<be>?sourceSystem=<src>&sourcePKey=<pk>`. Update: `PATCH /business-entity/public/api/v1/entity/<be>/<businessId>?sourceSystem=<src>`. Delete: `DELETE /business-entity/public/api/v1/entity/<be>/<businessId>?sourceSystem=<src>[&sourcePKey=<pk>]`. Read: `GET /business-entity/public/api/v1/entity/<be>/<businessId>` returns the full record when a search hit lacks nested field groups. Query-escape the values. Source-system names look like `c360.default.system`. Refines [L-MDM-008](../mdm/L-MDM-008.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
