---
type: "IDMC Lesson"
title: "Merge and unmerge MDM SaaS records over the public API"
description: "POST {mdm}/business-entity/public/api/v1/entity-group/<entity> with an array of up to 10 {sourcePKey, sourceSystem} or {businessId} joins them and answers the surviving businessId; POST .../entity-group/<entity>/<busine…"
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-155"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Merge and unmerge MDM SaaS records over the public API

POST {mdm}/business-entity/public/api/v1/entity-group/<entity> with an array of up to 10 {sourcePKey, sourceSystem} or {businessId} joins them and answers the surviving businessId; POST .../entity-group/<entity>/<businessId> with the records to take out splits them. A late record joined with {businessId} + its key kept the master's id. Survivorship is recomputed at once in both directions. Overturns 'merge is UI-only'.

# Evidence

20 of 20 made-up groups, 7 checks each, 2026-12-25[^evidence]

[^evidence]: Field evidence
