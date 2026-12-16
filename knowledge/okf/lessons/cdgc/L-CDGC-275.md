---
type: "IDMC Lesson"
title: "Idempotent catalog-source links: read GET search/v1/assets/<externalId>?segments=neighborhood:core.Resource before the relationship PATCH"
description: "To check whether a system asset is already linked to a catalog source, `GET https://idmc-api.<domain>.informaticacloud.com/data360/search/v1/assets/<externalId>?segments=neighborhood:core.Resource` (Bearer JWT + X-INFA-…"
tags: ["cdgc", "recipe", "409"]
x-idmc-id: "L-CDGC-275"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Idempotent catalog-source links: read GET search/v1/assets/<externalId>?segments=neighborhood:core.Resource before the relationship PATCH

To check whether a system asset is already linked to a catalog source, `GET https://idmc-api.<domain>.informaticacloud.com/data360/search/v1/assets/<externalId>?segments=neighborhood:core.Resource` (Bearer JWT + X-INFA-ORG-ID) returns neighborhood[0].neighbors[] {neighbor (name), details, paths[{association, curationStatus, from, to, fromType, toType}]}; the class id after `neighborhood:` filters the neighbour type. Only then send `PATCH .../data360/content/v1/assets/<externalId>?scheme=EXTERNAL` [{operation add|remove, segment:"relationship", items:[{fromExternalIdentity, toExternalIdentity, association}]}]. Checking first avoids the 409 on re-add and a failing remove of a non-existent link. Refines [L-CDGC-261](../cdgc/L-CDGC-261.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
