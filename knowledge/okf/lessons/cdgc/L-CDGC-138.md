---
type: "IDMC Lesson"
title: "An API Manager 503 means the plane is routed but empty"
description: "The 503 on -apigw was left as 'route exists, nothing behind it'."
tags: ["cdgc", "gotcha", "503"]
x-idmc-id: "L-CDGC-138"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/cdgc/L-CDGC-105.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An API Manager 503 means the plane is routed but empty

The 503 on -apigw was left as 'route exists, nothing behind it'. Bogus paths also 503 on two hosts, so it carries no meaning. Was believed 2026-07-25; overturned by [L-CDGC-105](../cdgc/L-CDGC-105.md) (API Manager hosts return nginx 503 on every path: an artifact, not a verdict).

# Evidence

Was believed 2026-07-25; overturned 2026-07-26 by L-CDGC-105[^evidence]

[^evidence]: Field evidence
