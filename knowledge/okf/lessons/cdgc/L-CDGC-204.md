---
type: "IDMC Lesson"
title: "A newly provisioned catalog tenant can have no built-in Data Element Classifications"
description: "In a catalog tenant provisioned the same day (by the first interactive open), an ES term query on `core.classType` = `core.DataElementClassification` and a knowledgeQuery search for 'Email' returned no classification as…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-204"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-17"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-17"}]
stale_after: "2027-02-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A newly provisioned catalog tenant can have no built-in Data Element Classifications

In a catalog tenant provisioned the same day (by the first interactive open), an ES term query on `core.classType` = `core.DataElementClassification` and a knowledgeQuery search for 'Email' returned no classification assets, although a PostgreSQL scan with Data Classification completed (including its Auto Classification step). So the manual PATCH of segment dataClassification ([L-CDGC-060](../cdgc/L-CDGC-060.md)) has no classification identity to add. Check that the library exists before planning classification work in a new org; opening the Classifications area in the UI once is the likely trigger (not yet verified).

# Evidence

0 DataElementClassification assets in the new tenant; 6 reviewed classifications could not be re-applied (2026-10-17)[^evidence]

[^evidence]: Field evidence
