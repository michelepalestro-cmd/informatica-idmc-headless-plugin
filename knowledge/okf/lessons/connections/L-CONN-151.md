---
type: "IDMC Lesson"
title: "Repoint assets from an old connector version to the new one: POST /api/v2/connectionMigration/migrate"
description: "`POST <serverUrl>/api/v2/connectionMigration/migrate` (icSessionId) body {sourceConn:<old-version connection name>, targetConn:<current-version connection name>, projectName (optional; omit = every asset that uses sourc…"
tags: ["connections", "route"]
x-idmc-id: "L-CONN-151"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Repoint assets from an old connector version to the new one: POST /api/v2/connectionMigration/migrate

`POST <serverUrl>/api/v2/connectionMigration/migrate` (icSessionId) body {sourceConn:<old-version connection name>, targetConn:<current-version connection name>, projectName (optional; omit = every asset that uses sourceConn)}. It does not edit in place: it copies the project folder and assets to a folder named `<original>_Migration_<jobId>` and swaps the connection in Source, Target and Lookup transformations of the copies. Response {id, name, count, status, objects[{name, type (e.g. DTEMPLATE), sourcePath, targetPath, status}]}. Bad ids answer MigrationSvc_034 'Object resolution failed'.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
