---
type: "IDMC Lesson"
title: "There is still no proven in-place user edit: change a user by delete and recreate"
description: "PUT and PATCH on the users collection returned 405 in July 2026, and PUT/PATCH on the item were recorded as 405 too; in-place edit remains unproven after the September DELETE finding."
tags: ["auth", "gotcha", "405"]
x-idmc-id: "L-AUTH-059"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# There is still no proven in-place user edit: change a user by delete and recreate

PUT and PATCH on the users collection returned 405 in July 2026, and PUT/PATCH on the item were recorded as 405 too; in-place edit remains unproven after the September DELETE finding. To change a field over REST, delete and recreate the user (the Admin UI can edit in place). Snapshot the users before any batch delete and test the recreate body on one seat first: a wrong body once stranded 27 seats, which were restored from the snapshot.

# Evidence

405 on PUT and PATCH (2026-07-05, 2026-07-25); 27 seats stranded then restored (2026-07-05)[^evidence]

[^evidence]: Field evidence
