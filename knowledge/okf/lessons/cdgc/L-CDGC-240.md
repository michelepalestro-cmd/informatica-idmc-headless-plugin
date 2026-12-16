---
type: "IDMC Lesson"
title: "Bulk asset read and the segment qualifiers"
description: "`POST https://<cdgc api host>/data360/search/v1/assets/details?scheme=internal|external&segments=<list>` with a JSON array of asset ids as the body (about 100 per call) reads many assets in one call."
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-240"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bulk asset read and the segment qualifiers

`POST https://<cdgc api host>/data360/search/v1/assets/details?scheme=internal|external&segments=<list>` with a JSON array of asset ids as the body (about 100 per call) reads many assets in one call. Segment values used: summary, hierarchy, hierarchy:all, hierarchy:selfAttributes, hierarchy:systemAttributes, hierarchy:customAttributes, lineage, lineage-level:dataset, lineage-level:column, lineage-direction:all|inbound|outbound, dataProfile, dataClassification, dataQuality, customAttributes, systemAttributes, all. Headers: IDS-SESSION-ID plus X-INFA-ORG-ID. Refines [L-CDGC-075](../cdgc/L-CDGC-075.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
