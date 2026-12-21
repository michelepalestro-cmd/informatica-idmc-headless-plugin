---
type: "IDMC Lesson"
title: "v3 user groups: create once, then change only membership; name and description are immutable, no GET or PUT by id"
description: "Verified live: `POST /public/core/v3/userGroups` with `{\"name\":\"<group>\",\"description\":\"<text>\",\"roles\":[\"<roleId>\",...],\"users\":[\"<userId>\",...]}` (roles required and non-empty); `GET /userGroups/<id>` and `PUT /userGr…"
tags: ["auth", "route", "405"]
x-idmc-id: "L-AUTH-120"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 user groups: create once, then change only membership; name and description are immutable, no GET or PUT by id

Verified live: `POST /public/core/v3/userGroups` with `{"name":"<group>","description":"<text>","roles":["<roleId>",...],"users":["<userId>",...]}` (roles required and non-empty); `GET /userGroups/<id>` and `PUT /userGroups/<id>` both answer 405 (the path allows only DELETE), so read through the list with `q=userGroupName=="<name>"`. `DELETE /public/core/v3/userGroups/<id>` deletes. Membership changes only through `PUT /userGroups/<id>/addRoles|removeRoles` (`{"roles":[<role names>]}`) and `addUsers|removeUsers` (`{"users":[<user names>]}`), adding before removing. A group's name and description cannot be changed after creation: to rename, create a new group, move members and roles, delete the old one.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
