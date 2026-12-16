---
type: "IDMC Lesson"
title: "Export body shape errors: V3API_007 and an empty `objects[]`"
description: "`objects[]` takes objects like `{\"id\":\"...\"}`; bare id strings, or an added `type` key, give 400 `V3API_007 Bad Request`."
tags: ["migration", "error", "400"]
x-idmc-id: "L-MIG-004"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Export body shape errors: V3API_007 and an empty `objects[]`

`objects[]` takes objects like `{"id":"..."}`; bare id strings, or an added `type` key, give 400 `V3API_007 Bad Request`. An empty `objects[]` gives 400, and `GET /public/core/v3/export` is 405.

# Evidence

live 2026-07-26; bare string ids confirmed 2026-09-28[^evidence]

[^evidence]: Field evidence
