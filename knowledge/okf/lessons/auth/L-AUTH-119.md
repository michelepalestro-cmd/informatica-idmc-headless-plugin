---
type: "IDMC Lesson"
title: "Role assignment to users matches the role's displayName, not roleName; SAML-mapped orgs reject the change"
description: "`PUT /public/core/v3/users/<id>/addRoles` and `/removeRoles` with `{\"roles\":[...]}` match the role's `displayName` (for example 'Data Integration Data Previewer'), not its `roleName` ('Data Preview'); sending roleName f…"
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-119"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Role assignment to users matches the role's displayName, not roleName; SAML-mapped orgs reject the change

`PUT /public/core/v3/users/<id>/addRoles` and `/removeRoles` with `{"roles":[...]}` match the role's `displayName` (for example 'Data Integration Data Previewer'), not its `roleName` ('Data Preview'); sending roleName fails for every role whose two names differ. Read both fields from `GET /public/core/v3/roles` and send `displayName` when it is set, else `roleName`. Roles a user already gets from a group need not be added directly, and a user must keep one direct role ([L-AUTH-104](../auth/L-AUTH-104.md)). The client's docs add that the API refuses role and group assignment changes when the org maps SAML groups and roles. Refines [L-AUTH-090](../auth/L-AUTH-090.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
