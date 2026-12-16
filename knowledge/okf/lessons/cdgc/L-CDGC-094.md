---
type: "IDMC Lesson"
title: "Marketplace v2: data-collections, delivery-targets and orders"
description: "`https://idmc-api.<domain>.informaticacloud.com/data360/marketplace/api/v2`: `GET /data-collections` (200), `GET|POST /delivery-targets` (POST 201 creates a delivery target for a collection) and `POST /orders` (201)."
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-094"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-10"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-10"}]
stale_after: "2026-11-07"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Marketplace v2: data-collections, delivery-targets and orders

`https://idmc-api.<domain>.informaticacloud.com/data360/marketplace/api/v2`: `GET /data-collections` (200), `GET|POST /delivery-targets` (POST 201 creates a delivery target for a collection) and `POST /orders` (201). Delivery templates are not on this plane: `/api/v2/delivery-targets/templates` is the wrong place (GET 400, POST 405).

# Evidence

POST 200/201 on targets and orders (2026-07-09); v2 collections totalCount 5 (2026-07-10)[^evidence]

[^evidence]: Field evidence
