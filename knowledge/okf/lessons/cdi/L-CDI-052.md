---
type: "IDMC Lesson"
title: "Delete mapping tasks and mappings with v2 DELETE and read the delete back"
description: "`DELETE /api/v2/mttask/<id>` → 200, and a read-back 403 means gone."
tags: ["cdi", "route", "403", "404"]
x-idmc-id: "L-CDI-052"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete mapping tasks and mappings with v2 DELETE and read the delete back

`DELETE /api/v2/mttask/<id>` → 200, and a read-back 403 means gone. Resolve the v2 id from a v3 id through `frsGuid`, never by name. `DELETE /api/v2/mapping/<id>` → 200, only when the mapping's `tasks[]` is empty (resolve it through `assetFrsGuid`). `/api/v2/dtemplate/<id>` is the wrong path (404 HTML), and a v3 objects DELETE returned 404. Delete tasks before mappings, with an export backup first.

# Evidence

200 per delete; read-back 403; mapping counts dropped (123 → 61 on one cleanup)[^evidence]

[^evidence]: Field evidence
