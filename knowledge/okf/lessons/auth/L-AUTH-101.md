---
type: "IDMC Lesson"
title: "Object ACLs: PUT /permissions/<aclId> updates, DELETE /permissions clears all, GET /permissions/checkAccess reports your own rights"
description: "Beyond list/add/delete-one, the v3 object-permissions resource has: `PUT /public/core/v3/objects/<id>/permissions/<aclId>` with the same `{principal:{type,name},permissions:{read,update,delete,execute,changePermission}}…"
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-101"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Object ACLs: PUT /permissions/<aclId> updates, DELETE /permissions clears all, GET /permissions/checkAccess reports your own rights

Beyond list/add/delete-one, the v3 object-permissions resource has: `PUT /public/core/v3/objects/<id>/permissions/<aclId>` with the same `{principal:{type,name},permissions:{read,update,delete,execute,changePermission}}` body to replace one entry; `DELETE /public/core/v3/objects/<id>/permissions` to remove every entry (back to unrestricted); `GET /public/core/v3/objects/<id>/permissions/<aclId>` for one entry; and `GET /public/core/v3/objects/<id>/permissions/checkAccess[?type=<asset type>]`, which returns the caller's own permissions including `create` (whether that asset type can be created in a project or folder). A duplicate add for the same principal is rejected. POST may return an array or a single object; accept both. Refines [L-AUTH-089](../auth/L-AUTH-089.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
