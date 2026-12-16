---
type: "IDMC Lesson"
title: "The publish body's data must be a JSON object: an array returns 500 ClassCastException"
description: "Sending `{\"data\":[{...}]}` to `asset/v1/publish` returns HTTP 500 with a ClassCastException."
tags: ["cai", "error", "500", "HTTP 500"]
x-idmc-id: "L-CAI-004"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The publish body's data must be a JSON object: an array returns 500 ClassCastException

Sending `{"data":[{...}]}` to `asset/v1/publish` returns HTTP 500 with a ClassCastException. Send `data` as a single object whose `attributes.assetPaths` is the array of paths.

# Evidence

500 ClassCastException with an array, 202 with an object (2026-09-24)[^evidence]

[^evidence]: Field evidence
