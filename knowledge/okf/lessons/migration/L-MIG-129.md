---
type: "IDMC Lesson"
title: "v3 export/import: 1000 objects per job, no schedule links, target org must be on the same or newer release, dynamic 'too many requests' limit"
description: "Vendor docs: an export or import job takes at most 1000 objects."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-129"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 export/import: 1000 objects per job, no schedule links, target org must be on the same or newer release, dynamic 'too many requests' limit

Vendor docs: an export or import job takes at most 1000 objects. Exported assets carry no schedule association, and exported schedules arrive unattached, so re-link schedules after import. Run state (sequence values, last run time) is not migrated either (use fetchState/loadState). The target org must be on the same or a newer IDMC release than the source, which can briefly fail across pods during staggered upgrades. Export and `GET /public/core/v3/objects` use a dynamic rate limit that answers 'too many requests' under load: back off and retry. On `objects`, a count over about 1000 can lag up to 90 seconds and may not be the first JSON field, so page with limit/skip until a short page rather than trusting count.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
