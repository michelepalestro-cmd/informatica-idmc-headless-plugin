---
type: "IDMC Lesson"
title: "Apply a data-element classification manually: PATCH segment dataClassification"
description: "Classifications are `core.DataElementClassification` assets: page an ES `term` query on `core.classType` = `core.DataElementClassification` and key the hits by `core.name` (e.g."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-060"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Apply a data-element classification manually: PATCH segment dataClassification

Classifications are `core.DataElementClassification` assets: page an ES `term` query on `core.classType` = `core.DataElementClassification` and key the hits by `core.name` (e.g. "Email", "Phone Number USA"). Apply one with `PATCH .../data360/content/v1/assets/<columnIdentity>?scheme=internal` and `[{"operation":"add","segment":"dataClassification","items":[{"core.identity":"<classificationIdentity>"}]}]`; the asset page then shows "Data Element Classifications Accepted". Only classifications that exist in the org can be applied (there may be First Name but no Full Name). Use this when Auto Classification infers nothing or to curate a reviewed list.

# Evidence

UI showed 'Data Element Classifications Accepted (1) Email' (2026-09-24); 6 classifications applied in each of two orgs[^evidence]

[^evidence]: Field evidence
