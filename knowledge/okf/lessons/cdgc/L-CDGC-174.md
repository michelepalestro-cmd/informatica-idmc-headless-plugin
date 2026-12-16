---
type: "IDMC Lesson"
title: "Batch term-to-asset links in one ccgf-contentv2 publish: one Content Publish Task per call, not per link"
description: "`POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-contentv2/api/v1/publish` with the identity headers plus `X-INFA-PRODUCT-ID: CDGC` and `{\"items\":[{\"operation\":\"INSERT\",\"elementType\":\"RELATIONSHIP\",\"type\":\"com.…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-174"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Batch term-to-asset links in one ccgf-contentv2 publish: one Content Publish Task per call, not per link

`POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-contentv2/api/v1/publish` with the identity headers plus `X-INFA-PRODUCT-ID: CDGC` and `{"items":[{"operation":"INSERT","elementType":"RELATIONSHIP","type":"com.infa.ccgf.models.governance.IClassTechnicalGlossaryBase","fromIdentity":"<asset externalId>","toIdentity":"BT-<n>","sourceIdentityType":"EXTERNAL","targetIdentityType":"EXTERNAL","attributes":{"core.curationStatus":"ACCEPTED","core.channels":["MANUAL"],"core.inferred":false}}, ...]}` answers 207 with a 201 per item and starts ONE Content Publish Task for the whole call. The relationship matches what the content PATCH writes (source = the harvested asset, target = the term, `core.associationKind` semanticKind) and the term shows ACCEPTED on the asset's `glossary` segment. Without `core.channels` and `core.inferred` the link is still accepted and shown, but its relationship document has empty channels and no inferred flag, unlike UI or PATCH links. The asset external id is the harvested form `<catalogSourceId>://<db>/<schema>/<table>[/<column>]~com.infa.odin.models.relational.<Table|Column>` ([L-CDGC-057](../cdgc/L-CDGC-057.md)). Skip pairs that are already linked, then read back each asset (`/data360/search/v1/assets/<identity>?scheme=internal&segments=glossary`) or search `elementType` RELATIONSHIP with this `type` and `core.targetIdentity` in your term ids.

# Evidence

2 links in one publish: 207, 2 x 201, 1 Content Publish Task; then 96 links in one publish: 207, 96 x 201, 1 Content Publish Task; 99 of 99 links read back on 90 assets[^evidence]

[^evidence]: Field evidence
