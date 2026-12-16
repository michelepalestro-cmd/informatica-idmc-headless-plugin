---
type: "IDMC Lesson"
title: "Migration-imported CAI assets need one UI Save in Process Designer before they can be published"
description: "The theory was that a v3 import fills the Explore catalog but not the designer's runtime repository, so publish answered BAD_REQUEST \"Invalid asset path\" until someone saved each asset in the designer (or rebuilt it wit…"
tags: ["cai", "wall"]
x-idmc-id: "L-CAI-100"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
status: "deprecated"
superseded_by: "/lessons/cai/L-CAI-020.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Migration-imported CAI assets need one UI Save in Process Designer before they can be published

The theory was that a v3 import fills the Explore catalog but not the designer's runtime repository, so publish answered BAD_REQUEST "Invalid asset path" until someone saved each asset in the designer (or rebuilt it with the OpenAPI 3.0 wizard). The paths sent were `<project>/<folder>/<name>`; with `Explore/<project>/<folder>/<name>.<TYPE>.xml` imported and even hand-built assets publish headless. Was believed 2026-09-09 to 2026-09-24; overturned by [L-CAI-003](../cai/L-CAI-003.md), [L-CAI-020](../cai/L-CAI-020.md).

# Evidence

BAD_REQUEST 'Invalid asset path' on imported connectors and processes (2026-09-09 to 2026-09-22)[^evidence]

[^evidence]: Field evidence
