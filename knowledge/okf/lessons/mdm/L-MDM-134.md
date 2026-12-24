---
type: "IDMC Lesson"
title: "The fast (FEP) connector lists only entities without a namespace prefix"
description: "`fetchTaskflowEntities` returned no target for an entity whose id was `<namespace>.<entity>` in a custom namespace, although the same generated mapping was recognised for a predefined `c360.*` entity."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-134"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The fast (FEP) connector lists only entities without a namespace prefix

`fetchTaskflowEntities` returned no target for an entity whose id was `<namespace>.<entity>` in a custom namespace, although the same generated mapping was recognised for a predefined `c360.*` entity. A copy of the same model saved with a plain id (no dot, no namespace) was recognised at once. Decide the entity id before the first record: records do not move between entities.

# Evidence

Same mapping generator against a namespaced entity (no target), a predefined entity and a plain-id copy (both recognised) (2026-12-23)[^evidence]

[^evidence]: Field evidence
