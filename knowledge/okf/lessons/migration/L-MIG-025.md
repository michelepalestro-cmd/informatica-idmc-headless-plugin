---
type: "IDMC Lesson"
title: "A clone inherits the template's logic and target properties"
description: "A cloned rule spec inherits the template's expression body, and a cloned task built from a template for another target type carries that type's target property map."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-025"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A clone inherits the template's logic and target properties

A cloned rule spec inherits the template's expression body, and a cloned task built from a template for another target type carries that type's target property map. Fix the logic or the properties before the first real run, or clone from a template of the same target type.

# Evidence

noted before the first run (2026-07-09 and 2026-09-22)[^evidence]

[^evidence]: Field evidence
