---
type: "IDMC Lesson"
title: "There is no licence inventory API; one per-org licence read exists"
description: "`/public/core/v3/licenses` -> 404 'No static resource'; `/api/v2/license` -> 404 on a sub-org (200 on another org); `/api/v2/org/<id>/license[s]` -> 404; `/api/v2/org/<id>` -> 403 REPO_10404 from a sub-org user."
tags: ["ipu-licensing", "wall", "403", "404", "REPO_10404"]
x-idmc-id: "L-IPU-029"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# There is no licence inventory API; one per-org licence read exists

`/public/core/v3/licenses` -> 404 'No static resource'; `/api/v2/license` -> 404 on a sub-org (200 on another org); `/api/v2/org/<id>/license[s]` -> 404; `/api/v2/org/<id>` -> 403 REPO_10404 from a sub-org user. `GET <serverUrl>/public/core/v3/license/org/<orgIdV3>` returns per-org licence detail (200) when given the 22-character v3 org id (the 6-character v2 id gives V3API_016); TRIAL licences came back without names and `customLimits: []`. Read the licence list in Administrator > Organization > Licenses (for a sub-org, the parent's Sub-Organizations > Licenses) or its CSV export ([L-IPU-028](../ipu-licensing/L-IPU-028.md)).

# Evidence

404s on two orgs (2026-07-25/26); license/org 200 with the v3 id and V3API_016 with the v2 id (2026-09-28)[^evidence]

[^evidence]: Field evidence
