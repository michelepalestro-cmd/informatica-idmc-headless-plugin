---
type: "IDMC Lesson"
title: "There is no public REST search, list or count of MDM records, so master-record counts cannot be read headless"
description: "Held while the probed routes were `.../entity/<be>/search` (404/405) and job routes."
tags: ["mdm", "wall"]
x-idmc-id: "L-MDM-069"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/mdm/L-MDM-025.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# There is no public REST search, list or count of MDM records, so master-record counts cannot be read headless

Held while the probed routes were `.../entity/<be>/search` (404/405) and job routes. `POST /search/public/api/v1/search` pages and exports master records, up to 10,000 per query. Was believed 2026-07-08 to 2026-09-27; overturned by [L-MDM-025](../mdm/L-MDM-025.md).

# Evidence

405/404 on the business-entity search route (2026-07-08 to 2026-07-26)[^evidence]

[^evidence]: Field evidence
