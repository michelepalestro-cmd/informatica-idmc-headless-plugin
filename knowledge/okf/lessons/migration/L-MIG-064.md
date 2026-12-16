---
type: "IDMC Lesson"
title: "An empty type-filtered census proves the type is unsupported"
description: "A type-filtered count of 0 from the v3 objects list was used as capability evidence."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-064"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
status: "deprecated"
superseded_by: "/lessons/migration/L-MIG-002.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An empty type-filtered census proves the type is unsupported

A type-filtered count of 0 from the v3 objects list was used as capability evidence. The filter is not validated: fabricated types return the same empty envelope. Was believed July 2026 to 2026-07-25; overturned by [L-MIG-002](../migration/L-MIG-002.md).

# Evidence

technique used across the July corpus[^evidence]

[^evidence]: Field evidence
