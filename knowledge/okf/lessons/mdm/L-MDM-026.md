---
type: "IDMC Lesson"
title: "Reference 360 search is live on /rdm-service/external/v1/search"
description: "`POST https://<pod>-mdm.<domain>.informaticacloud.com/rdm-service/external/v1/search` with an empty body returns `400 RDM.0040044 \"No input given to required...\"` (the validator was reached, so the verb exists), GET ret…"
tags: ["mdm", "overturned", "400", "405"]
x-idmc-id: "L-MDM-026"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reference 360 search is live on /rdm-service/external/v1/search

`POST https://<pod>-mdm.<domain>.informaticacloud.com/rdm-service/external/v1/search` with an empty body returns `400 RDM.0040044 "No input given to required..."` (the validator was reached, so the verb exists), GET returns 405 and a bogus twin 404. Reference 360 lookup is headless. `/rdm-service/api/v1/referenceDataSets` returns 404, which on its own is not evidence that Reference 360 is unavailable. Supersedes [L-MDM-065](../mdm/L-MDM-065.md).

# Evidence

400/405/404 controls (2026-07-26)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-065](../mdm/L-MDM-065.md)
