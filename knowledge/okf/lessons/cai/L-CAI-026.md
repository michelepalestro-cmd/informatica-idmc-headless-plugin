---
type: "IDMC Lesson"
title: "A published service connector has no endpoint of its own: wrap it in a process"
description: "Publishing a service connector makes it usable by processes, not callable over HTTP."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-026"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-10"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-10"}]
stale_after: "2027-01-08"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A published service connector has no endpoint of its own: wrap it in a process

Publishing a service connector makes it usable by processes, not callable over HTTP. To call it headless, build and publish a process that uses it; to check the connector on its own, use its Test action in the designer.

# Evidence

no endpoint after publish; the designer Test returned the expected rows (2026-09-10)[^evidence]

[^evidence]: Field evidence
