---
type: "IDMC Lesson"
title: "Create and read Marketplace data assets (data products) over REST"
description: "`POST https://idmc-api.<domain>.informaticacloud.com/data360/marketplace/api/v1/dataAssets` with the identity headers creates a data asset (201, status PUBLISHED); `GET` lists them with `totalCount`; a bad body gives 40…"
tags: ["cdgc", "overturned", "400"]
x-idmc-id: "L-CDGC-092"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create and read Marketplace data assets (data products) over REST

`POST https://idmc-api.<domain>.informaticacloud.com/data360/marketplace/api/v1/dataAssets` with the identity headers creates a data asset (201, status PUBLISHED); `GET` lists them with `totalCount`; a bad body gives 400 (the verb exists). The same create also answered on `cdgc-api`. The asset's `technicalAssetName` points it at the governed physical asset. `PUT` is vendor-documented and an idempotent update was reported; `.../dataAssets/<id>/dataElements` GET/POST/PUT are documented only.

# Evidence

201 and GET totalCount=5 all PUBLISHED (2026-07-04); another product created and read back (2026-08-20)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-132](../cdgc/L-CDGC-132.md)
