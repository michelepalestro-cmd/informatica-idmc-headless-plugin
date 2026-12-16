---
type: "IDMC Lesson"
title: "Role privilege edits: PUT addPrivileges/removePrivileges take privilege NAMES and return 204; create takes ids; a role must keep at least one privilege"
description: "`POST /public/core/v3/roles` takes `privileges` as privilege ids, but `PUT /public/core/v3/roles/<roleId>/addPrivileges` and `/removePrivileges` take `{\"privileges\":[\"<privilege name>\",...]}` with names such as `view.au…"
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-105"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Role privilege edits: PUT addPrivileges/removePrivileges take privilege NAMES and return 204; create takes ids; a role must keep at least one privilege

`POST /public/core/v3/roles` takes `privileges` as privilege ids, but `PUT /public/core/v3/roles/<roleId>/addPrivileges` and `/removePrivileges` take `{"privileges":["<privilege name>",...]}` with names such as `view.auditLog`, and answer 204. Three independent clients (a Python CLI, a Python SDK, a Terraform provider that translates ids into names before the call) do this. The vendor spec says removePrivileges cannot strip the last privilege, so add before you remove. An idempotent reconcile diffs the desired privilege set against `GET /roles?q=roleId=="<id>"&expand=privileges`, adds what is missing, then removes the extras. Rename or describe changes need a delete and recreate (the provider marks name and description ForceNew).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
