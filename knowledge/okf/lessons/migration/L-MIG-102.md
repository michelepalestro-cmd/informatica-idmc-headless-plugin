---
type: "IDMC Lesson"
title: "v3 Lookup fails the whole batch with V3API_LookupError_012 when any item is missing; parse the message and retry the rest"
description: "`POST /public/core/v3/lookup {\"objects\":[{\"path\",\"type\"},...]}` does not return partial results: if one object is missing the whole call errors with `V3API_LookupError_012`, and `error.message` lists every missing objec…"
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-102"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 Lookup fails the whole batch with V3API_LookupError_012 when any item is missing; parse the message and retry the rest

`POST /public/core/v3/lookup {"objects":[{"path","type"},...]}` does not return partial results: if one object is missing the whole call errors with `V3API_LookupError_012`, and `error.message` lists every missing object as `[type: <TYPE>, location: <path>]` entries (some types renamed, e.g. DTEMPLATE reported as MAPPING, so match on path only). Treating that error as 'all missing' inflates deployment plans. Chunk requests at 200, mark the listed paths missing, look the rest up again, bisect when the message cannot be matched, and treat a failing single-item call as missing. Do not rely on response order either: reconcile results by normalised path+type.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
