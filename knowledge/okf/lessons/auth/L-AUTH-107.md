---
type: "IDMC Lesson"
title: "Roles can be addressed by name: /public/core/v3/roles/name/<roleName>/addPrivileges and /removePrivileges"
description: "Besides `/roles/<roleId>/...`, the SDK calls `PUT /public/core/v3/roles/name/<roleName>/addPrivileges` and `.../removePrivileges` with `{\"privileges\":[\"<privilege name>\"]}`, which saves a lookup when a role's name is st…"
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-107"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Roles can be addressed by name: /public/core/v3/roles/name/<roleName>/addPrivileges and /removePrivileges

Besides `/roles/<roleId>/...`, the SDK calls `PUT /public/core/v3/roles/name/<roleName>/addPrivileges` and `.../removePrivileges` with `{"privileges":["<privilege name>"]}`, which saves a lookup when a role's name is stable across orgs and its id is not. URL-encode role names that contain spaces. Untested in the SDK (no tests cover it).

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
