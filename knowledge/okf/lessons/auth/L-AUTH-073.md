---
type: "IDMC Lesson"
title: "v3 license/org needs the 22-character id; there is no licence inventory route on some orgs"
description: "`GET /public/core/v3/license/org/<orgIdV3>` returned per-org licence detail (200; trial licences came without names and `customLimits=[]`), while the 6-character id returned `V3API_016`."
tags: ["auth", "route", "404"]
x-idmc-id: "L-AUTH-073"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 license/org needs the 22-character id; there is no licence inventory route on some orgs

`GET /public/core/v3/license/org/<orgIdV3>` returned per-org licence detail (200; trial licences came without names and `customLimits=[]`), while the 6-character id returned `V3API_016`. There was no licence inventory route on a sub-org: `/public/core/v3/licenses` returned `404 No static resource`, `/api/v2/license` 404 (200 on another org) and `/api/v2/org/<id>/license[s]` 404. Read the inventory in Administrator > Organization > Licenses, or for a sub-org in the parent's Sub-Organizations > Licenses.

# Evidence

Live reads (2026-07-25/26 and 2026-09-28)[^evidence]

[^evidence]: Field evidence
