---
type: "IDMC Lesson"
title: "403 MigrationSvc_038 is a permission gate; for Add-On Bundle templates it can persist"
description: "`403 MigrationSvc_038` \"User does not have required permissions\" on `POST /public/core/v3/export` is a permission gate, not a missing route or entitlement: an empty-body POST returns 400 (the route is writable), and gra…"
tags: ["auth", "error", "400", "403"]
x-idmc-id: "L-AUTH-068"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 403 MigrationSvc_038 is a permission gate; for Add-On Bundle templates it can persist

`403 MigrationSvc_038` "User does not have required permissions" on `POST /public/core/v3/export` is a permission gate, not a missing route or entitlement: an empty-body POST returns 400 (the route is writable), and granting the migration (export/import) and object-admin role, about a one-minute Administrator change, turned the 403 into 200. For Add-On Bundle templates such as `dsst__copy_data_new_tgt` and `dlt__copy_data` the 403 persisted for a non-admin user in some orgs and not in others (disputed); bundle content is system content, so create mapping tasks over the template rather than exporting it.

# Evidence

403 then 200 after the role grant (2026-07-05/06); bundle-template 403 on 2026-09-22 and 2026-09-29 but not on 2026-09-23[^evidence]

[^evidence]: Field evidence
