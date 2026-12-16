---
type: "IDMC Lesson"
title: "v3 PATCH works on /folders/<id>, /projects/<id> and the /name/ forms (204); only /projects/<id>/folders/<id> is 404"
description: "`PATCH /public/core/v3/folders/<folderId>` with `{\"name\",\"description\"}` (either one) answers 204 for a folder in any project, as do `PATCH /public/core/v3/projects/<projectId>`, `/projects/name/<url-encoded project>` a…"
tags: ["migration", "route", "404"]
x-idmc-id: "L-MIG-105"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 PATCH works on /folders/<id>, /projects/<id> and the /name/ forms (204); only /projects/<id>/folders/<id> is 404

`PATCH /public/core/v3/folders/<folderId>` with `{"name","description"}` (either one) answers 204 for a folder in any project, as do `PATCH /public/core/v3/projects/<projectId>`, `/projects/name/<url-encoded project>` and `/projects/name/<project>/folders/name/<folder>` (verified live). Only the documented `/projects/<projectId>/folders/<folderId>` form returns 404 'No static resource'. The success body is empty, so read back. Folders can also be created at `POST /projects/name/<project>/folders`, and `POST /public/core/v3/folders` creates in the Default project; v3 object ids equal project and folder ids. Refines [L-MIG-085](../migration/L-MIG-085.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
