---
type: "IDMC Lesson"
title: "Removing a role from a group's last role, or a user's last direct role, is refused; the v3 error codes"
description: "`PUT /public/core/v3/users/<id>/removeRoles` that would leave the user with no direct role fails 400 `V3API_IDSError_048` 'Failed to remove role(s) from the user <id>' wrapping `V3API_IDSError_044` 'The group must have…"
tags: ["auth", "error", "400"]
x-idmc-id: "L-AUTH-104"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Removing a role from a group's last role, or a user's last direct role, is refused; the v3 error codes

`PUT /public/core/v3/users/<id>/removeRoles` that would leave the user with no direct role fails 400 `V3API_IDSError_048` 'Failed to remove role(s) from the user <id>' wrapping `V3API_IDSError_044` 'The group must have at least one role' - IDMC keeps a user's direct roles in a hidden per-user group, whatever roles their user groups grant. `PUT /userGroups/<id>/addRoles|removeRoles` take `{"roles":[<role names>]}` and `addUsers|removeUsers` take `{"users":[<user names>]}`; a group must keep at least one role. Refines [L-AUTH-090](../auth/L-AUTH-090.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
