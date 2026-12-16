---
type: "IDMC Lesson"
title: "POST /api/v2/mapping is not a create surface; v3 objects POST is 405"
description: "No REST call creates a mapping design directly."
tags: ["cdi", "wall"]
x-idmc-id: "L-CDI-020"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# POST /api/v2/mapping is not a create surface; v3 objects POST is 405

No REST call creates a mapping design directly. Do not debug the body. Author through import packages instead (a cloned or synthesized DTEMPLATE, then a v2 task over it). The vendor previewed a mapping-design API for about late 2026, GA about 2027 (documented in a July 2026 conversation, unproven).

# Evidence

400 HTML "Internal error, please contact technical support"; `/api/v2/Mapping` 404; `POST /public/core/v3/objects` 405; `/public/core/v3/mappings` 404; still true 2026-09-29[^evidence]

[^evidence]: Field evidence
