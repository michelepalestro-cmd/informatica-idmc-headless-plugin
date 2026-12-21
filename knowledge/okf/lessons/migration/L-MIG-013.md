---
type: "IDMC Lesson"
title: "`importSpecification.objectSpecification` returned V3API_007 in every shape"
description: "Mapping a package object onto a chosen existing target object (`objectSpecification: [{sourceObjectId, existingTargetObjectId | existingObjectId}]`) was rejected with V3API_007 in every shape tried."
tags: ["migration", "error"]
x-idmc-id: "L-MIG-013"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# `importSpecification.objectSpecification` returned V3API_007 in every shape

Mapping a package object onto a chosen existing target object (`objectSpecification: [{sourceObjectId, existingTargetObjectId | existingObjectId}]`) was rejected with V3API_007 in every shape tried. Use name-based REUSE, or edit the package so it references the target object by name.

# Evidence

V3API_007 each time (2026-09-28)[^evidence]

[^evidence]: Field evidence
