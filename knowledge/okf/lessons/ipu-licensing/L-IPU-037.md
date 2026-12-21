---
type: "IDMC Lesson"
title: "An absent privilege is weak evidence of a missing SKU"
description: "The API developer portal was flagged as the one likely genuine entitlement gap in the API family: API Manager privileges were present, no Developer Portal privilege existed among about 660 privileges (only B2B partner-p…"
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-037"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An absent privilege is weak evidence of a missing SKU

The API developer portal was flagged as the one likely genuine entitlement gap in the API family: API Manager privileges were present, no Developer Portal privilege existed among about 660 privileges (only B2B partner-portal ones), and `GET /public/api/v1/apiPortal` returned 404. That rests on an absent privilege, which is weak evidence; confirm in Administrator whether a distinct developer-portal add-on exists before escalating.

# Evidence

Privilege facet and a 404 only (2026-07-04, 2026-07-25)[^evidence]

[^evidence]: Field evidence
