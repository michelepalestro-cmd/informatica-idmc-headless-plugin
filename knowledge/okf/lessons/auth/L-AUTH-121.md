---
type: "IDMC Lesson"
title: "A role cannot be left without privileges: V3API_IDSError_088"
description: "`PUT /public/core/v3/roles/<id>/removePrivileges` (or `/roles/name/<name>/removePrivileges`) that would leave the role with no privileges fails with `V3API_IDSError_088`, and `POST /public/core/v3/roles` needs a name an…"
tags: ["auth", "error"]
x-idmc-id: "L-AUTH-121"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A role cannot be left without privileges: V3API_IDSError_088

`PUT /public/core/v3/roles/<id>/removePrivileges` (or `/roles/name/<name>/removePrivileges`) that would leave the role with no privileges fails with `V3API_IDSError_088`, and `POST /public/core/v3/roles` needs a name and at least one privilege id. The v3 Roles API has no general update: the only change to an existing custom role is adding or removing privileges, so add the replacement privileges first, then remove. An org exposes 600+ privileges (625 across 19 services in one dev org). Refines [L-AUTH-105](../auth/L-AUTH-105.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
