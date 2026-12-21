---
type: "IDMC Lesson"
title: "Dependency closure through the v3 references API"
description: "`GET /public/core/v3/objects/<frsGuid>/references?refType=uses&limit=50&skip=<n>` (and `refType=usedBy`) returns `references[]` with `id`, `path` and `documentType`."
tags: ["migration", "route"]
x-idmc-id: "L-MIG-034"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Dependency closure through the v3 references API

`GET /public/core/v3/objects/<frsGuid>/references?refType=uses&limit=50&skip=<n>` (and `refType=usedBy`) returns `references[]` with `id`, `path` and `documentType`. Walk it for every scoped object (a small thread pool is fine) and report what lies outside the scope: runtime environments, connections, bundle templates and bundle rule specs are dependencies, not scope creep.

# Evidence

223 objects referencing 0 missing objects; 25 legitimate outside dependencies (2026-09-28)[^evidence]

[^evidence]: Field evidence
