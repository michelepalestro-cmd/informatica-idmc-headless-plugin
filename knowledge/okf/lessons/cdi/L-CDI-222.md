---
type: "IDMC Lesson"
title: "TagObjects: bundle content refuses tags, MDM app and CAI content accept them; hyphenated tags work; delete an empty tag through FRS"
description: "`POST /public/core/v3/TagObjects` answers 207."
tags: ["cdi", "gotcha", "404", "FRS_037"]
x-idmc-id: "L-CDI-222"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# TagObjects: bundle content refuses tags, MDM app and CAI content accept them; hyphenated tags work; delete an empty tag through FRS

`POST /public/core/v3/TagObjects` answers 207. Each Add-On Bundle item (bundle mappings, mapplets, cleanses) comes back `FAILED ... skipped has no READ permission`, even for an org administrator. Objects inside installed MDM app projects, CAI assets (stuck published ones included), the system API policy and DQ preview mappings return SUCCESS. Tag names with a hyphen work, and `GET /public/core/v3/objects?q=tag=='<tag>'` reads them back. `UntagObjects` takes the same body. A tag with no documents left still exists in FRS `Tags`: `DELETE https://<pod>.<domain>.informaticacloud.com/frs/api/v1/Tags('<tagId>')` with `IDS-SESSION-ID` returns 204, and the read-back is 404 `FRS_037` (no artifact).

# Evidence

207 per-item results on a 20-object type probe; tag-query read-back; DELETE 204 then 404 FRS_037[^evidence]

[^evidence]: Field evidence
