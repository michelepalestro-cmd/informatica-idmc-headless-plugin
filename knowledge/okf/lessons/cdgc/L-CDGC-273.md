---
type: "IDMC Lesson"
title: "Marketplace v2 data-collections lifecycle: PATCH answers 204 or 202 (async job for category/stakeholder changes); membership via PATCH .../data-assets"
description: "On `https://idmc-api.<domain>.informaticacloud.com/data360/marketplace/api/v2` with Bearer JWT: `GET /data-collections?search=<name>&offset=<n>&limit=<n>` finds a collection by name; `GET /data-collections/<id>?segments…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-273"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Marketplace v2 data-collections lifecycle: PATCH answers 204 or 202 (async job for category/stakeholder changes); membership via PATCH .../data-assets

On `https://idmc-api.<domain>.informaticacloud.com/data360/marketplace/api/v2` with Bearer JWT: `GET /data-collections?search=<name>&offset=<n>&limit=<n>` finds a collection by name; `GET /data-collections/<id>?segments=<list>`; `POST /data-collections` -> 201; `PATCH /data-collections/<id>` -> 204 when applied immediately, or 202 when the change (category or stakeholders) was queued as a background job, so re-read before assuming it landed; `DELETE /data-collections/<id>` -> 204. Attach or detach data assets with `PATCH /data-collections/<id>/data-assets` {"operation":"add"|"remove","dataAssetIds":["<id>"]} -> 204, list them with `GET .../data-assets?offset&limit`. Delivery targets: `PATCH|DELETE /delivery-targets/<id>` -> 204. Refines [L-CDGC-094](../cdgc/L-CDGC-094.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
