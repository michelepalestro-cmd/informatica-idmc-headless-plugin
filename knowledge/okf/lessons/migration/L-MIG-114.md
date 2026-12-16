---
type: "IDMC Lesson"
title: "v3 references carry appContextId, the v2 id: the bridge across the v3-ids-don't-work-on-v2 rule"
description: "v3 `objects`/`lookup` ids are federated ids and fail on v2 endpoints."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-114"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 references carry appContextId, the v2 id: the bridge across the v3-ids-don't-work-on-v2 rule

v3 `objects`/`lookup` ids are federated ids and fail on v2 endpoints. `GET <baseApiUrl>/public/core/v3/objects/<federatedId>/references?refType=Uses|usedBy&limit=50&skip=<n>` (at most 50 per page) returns references that each carry `appContextId`, the service-specific id that v2 task, job and connection calls accept. Use `usedBy` on a connection to list every asset that a connection update affects, before you change it. Refines [L-MIG-034](../migration/L-MIG-034.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
