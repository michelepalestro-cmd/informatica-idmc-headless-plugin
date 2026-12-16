---
type: "IDMC Lesson"
title: "403 MigrationSvc_038 is a role gap; for Add-On Bundle templates it is org- and user-dependent"
description: "403 `MigrationSvc_038 'User does not have required permissions'` on export means the user lacks the migration (export/import) role, while an empty-body POST returning 400 proves the route is writable."
tags: ["migration", "error", "400", "403"]
x-idmc-id: "L-MIG-006"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 403 MigrationSvc_038 is a role gap; for Add-On Bundle templates it is org- and user-dependent

403 `MigrationSvc_038 'User does not have required permissions'` on export means the user lacks the migration (export/import) role, while an empty-body POST returning 400 proves the route is writable. Granting the migration and object-admin roles in Administrator takes about a minute and is free. Exporting Add-On Bundle templates (for example `dsst__copy_data_new_tgt`, `dlt__copy_data`) can return the same 403 for a non-admin while user-owned objects export fine, and the result differed by org and date; do not depend on exporting bundle content (import with REUSE instead).

# Evidence

403 before and 200 after the grant (2026-07-05/06); bundle 403 seen and not reproduced in different orgs (2026-09-22 to 2026-09-29)[^evidence]

[^evidence]: Field evidence
