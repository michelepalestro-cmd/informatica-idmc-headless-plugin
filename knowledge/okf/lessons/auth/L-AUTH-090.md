---
type: "IDMC Lesson"
title: "Role, group and membership writes: the 'must not be empty' message names the Java field, not the JSON property"
description: "`POST /public/core/v3/roles` answers \"Field 'privilegeIds' must not be empty\", yet a body with `privilegeIds` gets a bare 400 V3API_007; the JSON property is `privileges`, a list of privilege ids (read them with `GET /r…"
tags: ["auth", "gotcha", "400"]
x-idmc-id: "L-AUTH-090"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Role, group and membership writes: the 'must not be empty' message names the Java field, not the JSON property

`POST /public/core/v3/roles` answers "Field 'privilegeIds' must not be empty", yet a body with `privilegeIds` gets a bare 400 V3API_007; the JSON property is `privileges`, a list of privilege ids (read them with `GET /roles?q=roleId==%22<id>%22&expand=privileges`; 'Default'-status privileges are accepted) -> 201. In the same way `POST /userGroups` names 'roleIds' but takes `roles` (role ids), and `PUT /userGroups/<id>/addUsers` names 'userNames' but takes `users` (user names) -> 204. `PUT /users/<id>/removeRoles` and `/addRoles` take `roles` as role NAMES (a bad value is reported as 'name is invalid'), `/removeGroups` and `/addGroups` take `groups` as group names. A user must keep one direct role: removing the last one answers 400 V3API_IDSError_044 "The group must have at least one role" (it means the user), so add the new role before removing the old ones. When a correctly named body gets a bare V3API_007, drop the Ids/Names suffix. In `q=` filters, URL-encode the double quotes and spaces (`roleName==%22Data%20Viewer%22`).

# Evidence

role create 400 with privilegeIds, 201 with privileges; group create and addUsers 400 with the validator's names, 201/204 with roles/users; removeGroups by name 204; removeRoles of all six direct roles 400 IDSError_044, then addRoles + removeRoles by name 204 (2026-10-13)[^evidence]

[^evidence]: Field evidence
