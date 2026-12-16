---
type: "IDMC Lesson"
title: "Renames, moves and Run On changes: unpublish, change, republish; recreate rather than rename by import"
description: "A published process must be unpublished before its name, API name, Run On or Applies To can change, and then republished."
tags: ["cai", "gotcha", "404"]
x-idmc-id: "L-CAI-012"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Renames, moves and Run On changes: unpublish, change, republish; recreate rather than rename by import

A published process must be unpublished before its name, API name, Run On or Applies To can change, and then republished. A process moved to another folder is republished from its new Explore path. Import-based renames of published processes hung; recreating the connector, connection and processes under the new names, publishing them, switching callers, then unpublishing and deleting the old assets worked. Callers that still use an old name get 404 from the runtime until they are switched.

# Evidence

9-asset rename (2026-09-26); folder moves re-verified live (2026-09-24); Design guide p.203, Invoke guide p.9[^evidence]

[^evidence]: Field evidence
