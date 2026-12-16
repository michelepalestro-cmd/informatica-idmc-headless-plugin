---
type: "IDMC Lesson"
title: "Marketplace integration reads on the idmc-api plane: integration/dataAssets, integration/provisioning/deliveryTemplates filters, integration/model/customAttributes"
description: "Under `https://idmc-api.<domain>.informaticacloud.com/data360/marketplace/api/v1/integration/` (Bearer JWT): `GET dataAssets?search=<s>&status=<s>&fields=<f>&offset=<n>&limit=50` pages data assets with a total count; `G…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-274"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Marketplace integration reads on the idmc-api plane: integration/dataAssets, integration/provisioning/deliveryTemplates filters, integration/model/customAttributes

Under `https://idmc-api.<domain>.informaticacloud.com/data360/marketplace/api/v1/integration/` (Bearer JWT): `GET dataAssets?search=<s>&status=<s>&fields=<f>&offset=<n>&limit=50` pages data assets with a total count; `GET provisioning/deliveryTemplates` filters by search, fields, ids, status, deliveryType, isDefault, deliveryMethodIds, deliveryFormatIds, templateOwnerUserIds, createdDateFrom/To, modifiedDateFrom/To, offset, limit, sortByField, sort, which lets a script pick the template for a technology without hard-coding UUIDs; `GET model/customAttributes` maps tenant custom-attribute names to the ids collection payloads need. This is the idmc-api counterpart to the cdgc-api `cdmp-marketplace/api/v1/provisioning/*` reads. Refines [L-CDGC-095](../cdgc/L-CDGC-095.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
