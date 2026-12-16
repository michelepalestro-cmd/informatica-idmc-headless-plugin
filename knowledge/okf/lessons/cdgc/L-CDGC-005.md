---
type: "IDMC Lesson"
title: "Host map: which CDGC plane answers on which host"
description: "`idmc-api.<domain>.informaticacloud.com` serves `/data360/search/api/v1/search`, `/data360/search/v1/assets...`, `/data360/content/v1/assets...`, `/data360/executable/v1/...`, `/data360/observable/...`, `/data360/catalo…"
tags: ["cdgc", "overturned", "404"]
x-idmc-id: "L-CDGC-005"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Host map: which CDGC plane answers on which host

`idmc-api.<domain>.informaticacloud.com` serves `/data360/search/api/v1/search`, `/data360/search/v1/assets...`, `/data360/content/v1/assets...`, `/data360/executable/v1/...`, `/data360/observable/...`, `/data360/catalog-source-management/v1/...` and `/data360/marketplace/api/v1|v2/...`. `cdgc-api.<domain>.informaticacloud.com` serves `/ccgf-catalog-source-management/api/v1/datasources...`, `/ccgf-contentv2/api/v1/publish`, `/ccgf-searchv2/api/v1/search` and `/cdmp-marketplace/api/v1/provisioning/*` (the executable run path and Marketplace dataAssets also answered there). `ccgf-api.<domain>.informaticacloud.com` served `/ccgf-orchestration-management-api-server/...` to a browser session. `<pod>-cdgc.<domain>` has no DNS, and the platform pod host does not serve data360: a 404 there is a wrong-host result, not a missing feature.

# Evidence

200/201/207 per route between 2026-06-28 and 2026-09-29; DNS failure for <pod>-cdgc (2026-07-26)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-137](../cdgc/L-CDGC-137.md)
