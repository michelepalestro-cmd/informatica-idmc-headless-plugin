---
type: "IDMC Lesson"
title: "Marketplace v1: collections, categories, terms of use and orders"
description: "On `idmc-api` with the three identity headers: `GET|POST /data360/marketplace/api/v1/dataCollections` (201, PUBLISHED, with a category), `categories` (200/201), `termsOfUse` (201; `type` CONSTRAINED, NEUTRAL or PERMISSI…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-093"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Marketplace v1: collections, categories, terms of use and orders

On `idmc-api` with the three identity headers: `GET|POST /data360/marketplace/api/v1/dataCollections` (201, PUBLISHED, with a category), `categories` (200/201), `termsOfUse` (201; `type` CONSTRAINED, NEUTRAL or PERMISSIVE, `acknowledgement` BOOLEAN, `status` ENABLED) and `orders` (201, status PENDING until fulfilled). Re-GET after every write.

# Evidence

201s with re-GET confirmation[^evidence]

[^evidence]: Field evidence
