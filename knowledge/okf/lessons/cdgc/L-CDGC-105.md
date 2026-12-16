---
type: "IDMC Lesson"
title: "API Manager hosts return nginx 503 on every path: an artifact, not a verdict"
description: "In the governance family's neighbour service, `<pod>-apigw` and `<pod>-apim` both answer nginx 503 for every path, including bogus ones: a load balancer with no backend attached."
tags: ["cdgc", "overturned", "404", "503"]
x-idmc-id: "L-CDGC-105"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# API Manager hosts return nginx 503 on every path: an artifact, not a verdict

In the governance family's neighbour service, `<pod>-apigw` and `<pod>-apim` both answer nginx 503 for every path, including bogus ones: a load balancer with no backend attached. That is an artifact and carries no per-path meaning. `/public/apim/v1/apis` (and variants) 404 while the DataServiceApiMgmt engine ran; the developer portal `/public/api/v1/apiPortal` 404s and is the one likely true entitlement gap (inferred from an absent privilege, weak evidence).

# Evidence

503 on real and bogus paths on both hosts[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-138](../cdgc/L-CDGC-138.md)
