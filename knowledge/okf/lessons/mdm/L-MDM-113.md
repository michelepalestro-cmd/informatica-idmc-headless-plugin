---
type: "IDMC Lesson"
title: "MDM record reads: by source key, contributing source records (entity-member), and the _skipLookup/_showContentMeta/_showPending flags"
description: "`GET <mdmHost>/business-entity/public/api/v1/entity/<be>/<sourceSystem>/<sourcePKey>` reads the active master record for a source key; `GET .../entity-member/<be>/<businessId>` lists the source records (sourceSystem, so…"
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-113"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM record reads: by source key, contributing source records (entity-member), and the _skipLookup/_showContentMeta/_showPending flags

`GET <mdmHost>/business-entity/public/api/v1/entity/<be>/<sourceSystem>/<sourcePKey>` reads the active master record for a source key; `GET .../entity-member/<be>/<businessId>` lists the source records (sourceSystem, sourcePKey) that contribute to a master. Both reads and `.../entity/<be>/<businessId>` accept `_skipLookup=true` (picklist values from the Business 360 store, faster but possibly stale versus Reference 360), `_showContentMeta=true` (trust scores, survivorship, failed data-enhancement rules) and `_showPending=true` (records pending approval). Header `IDS-SESSION-ID`; fields the role cannot read are silently omitted.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
