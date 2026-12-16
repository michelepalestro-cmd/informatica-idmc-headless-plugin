---
type: "IDMC Lesson"
title: "Inventory traps in v3 objects: linear taskflows are WORKFLOW, and references page at 50"
description: "`GET /public/core/v3/objects?q=type=='TASKFLOW'` returns only advanced taskflows."
tags: ["migration", "gotcha", "400"]
x-idmc-id: "L-MIG-072"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Inventory traps in v3 objects: linear taskflows are WORKFLOW, and references page at 50

`GET /public/core/v3/objects?q=type=='TASKFLOW'` returns only advanced taskflows. Linear taskflows are type `WORKFLOW` and need their own query: one org showed 1 vs 8. `GET /public/core/v3/objects/<id>/references?refType=uses` rejects `limit=200` with 400 `V3API_ObjectReferenceError_02` 'Invalid limit parameter'. Use `limit=50` and page with `skip`. Leaving out `refType` is also a 400. A pre-delete used-by check that misses either returns a clean result that is wrong.

# Evidence

Two orgs of evidence; 1 vs 8 taskflows and the limit=200 400 reproduced (2026-09-30)[^evidence]

[^evidence]: Field evidence
