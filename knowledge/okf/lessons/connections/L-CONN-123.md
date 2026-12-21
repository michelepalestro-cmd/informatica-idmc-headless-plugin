---
type: "IDMC Lesson"
title: "Renaming a v2 connection with a name-only body: 403 'There is no connector with type= TOOLKIT' (APP_10501)"
description: "`POST /api/v2/connection/<id>` with only the new name (or a partial body) answers 403 APP_10501 \"There is no connector with type= TOOLKIT\": the update is a full replacement, not a patch."
tags: ["connections", "error", "403", "APP_10501"]
x-idmc-id: "L-CONN-123"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Renaming a v2 connection with a name-only body: 403 'There is no connector with type= TOOLKIT' (APP_10501)

`POST /api/v2/connection/<id>` with only the new name (or a partial body) answers 403 APP_10501 "There is no connector with type= TOOLKIT": the update is a full replacement, not a patch. Send the full GET body with the new name and every masked secret re-supplied ([L-CONN-105](../connections/L-CONN-105.md)); the id and all bindings stay the same. Refines [L-CONN-105](../connections/L-CONN-105.md).

# Evidence

403 APP_10501 on the name-only POST; four renames with the full body succeeded and tested 200 (2026-10-16)[^evidence]

[^evidence]: Field evidence
