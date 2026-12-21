---
type: "IDMC Lesson"
title: "A catalog source that holds a connection blocks the connection delete"
description: "`DELETE /api/v2/connection/<id>` returns 403 `REPO_10242` while mappings reference the connection."
tags: ["cdgc", "error", "403", "REPO_10242"]
x-idmc-id: "L-CDGC-048"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A catalog source that holds a connection blocks the connection delete

`DELETE /api/v2/connection/<id>` returns 403 `REPO_10242` while mappings reference the connection. Once those are gone, a generic "asset used by another asset" means a catalog source still holds it: purge the source (or repoint it) before deleting the connection.

# Evidence

Error progression REPO_10242 -> used by another asset[^evidence]

[^evidence]: Field evidence
