---
type: "IDMC Lesson"
title: "Related records of a master: POST /business-entity/public/api/v1/related-entities/<businessId>"
description: "Body `{\"_page\":0,\"_size\":50,\"_anchorBusinessEntity\":[\"<be1>\",\"<be2>\"],\"_relationship\":\"<relId,...>\"}`: `_size` at most 50, up to 10 anchor entities, at most 10,000 relationships in total."
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-115"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Related records of a master: POST /business-entity/public/api/v1/related-entities/<businessId>

Body `{"_page":0,"_size":50,"_anchorBusinessEntity":["<be1>","<be2>"],"_relationship":"<relId,...>"}`: `_size` at most 50, up to 10 anchor entities, at most 10,000 relationships in total. The reply's `content[]` holds `relation` (`_from`, `_to`, `_meta` with relationship id, state, audit fields) and `targetEntity` (`_meta` with businessEntity, businessId, state, consolidation, validation), plus `resultsInPage`, `size`, `page`. Relationships made through a business-entity reference attribute are not returned, and a business id that exists in several anchor entities returns nothing.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
