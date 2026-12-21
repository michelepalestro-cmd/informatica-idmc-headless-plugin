---
type: "IDMC Lesson"
title: "v2 user update by v3 user id fails 403 REPO_10704; change users only through v3 membership PUTs"
description: "`POST /api/v2/user/<v3 userId>` (legacy v2 update, XML) answered 403 `<code>REPO_10704</code>` 'Internal error."
tags: ["auth", "error", "403", "REPO_10704"]
x-idmc-id: "L-AUTH-100"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 user update by v3 user id fails 403 REPO_10704; change users only through v3 membership PUTs

`POST /api/v2/user/<v3 userId>` (legacy v2 update, XML) answered 403 `<code>REPO_10704</code>` 'Internal error. An error occurred while loading the user.' for a freshly created, not yet activated user (earlier testing saw 400). In-place scalar edits (name, email, time zone) stayed unavailable; group and role changes work through `PUT /public/core/v3/users/<id>/addGroups|removeGroups|addRoles|removeRoles`. Roles a user already gets from a group need no direct assignment. Refines [L-AUTH-059](../auth/L-AUTH-059.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
