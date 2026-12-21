---
type: "IDMC Lesson"
title: "Render a mapping diagram: GET /api/v2/mapping/<id>/image?deployed=true|false"
description: "`GET <serverUrl>/api/v2/mapping/<v2 mappingId>/image?deployed=<true|false>` (icSessionId) returns an image of the mapping canvas; deployed=true renders the deployed version."
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-325"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Render a mapping diagram: GET /api/v2/mapping/<id>/image?deployed=true|false

`GET <serverUrl>/api/v2/mapping/<v2 mappingId>/image?deployed=<true|false>` (icSessionId) returns an image of the mapping canvas; deployed=true renders the deployed version. Useful for documentation or review packs without opening the designer. Uses the v2 mapping id, not the v3 federated id.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
