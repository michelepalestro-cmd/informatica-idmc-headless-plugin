---
type: "IDMC Lesson"
title: "A connection delete is blocked first by mappings (REPO_10242), then by catalog sources"
description: "`DELETE /api/v2/connection/<id>` returns 403 `REPO_10242` while any mapping still references the connection; delete those mappings first."
tags: ["org-cleanup", "error", "403", "REPO_10242"]
x-idmc-id: "L-CLEAN-007"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A connection delete is blocked first by mappings (REPO_10242), then by catalog sources

`DELETE /api/v2/connection/<id>` returns 403 `REPO_10242` while any mapping still references the connection; delete those mappings first. If the error then becomes a generic 'The asset is used by another asset', a CDGC catalog source holds the connection: remove the source (the definition delete is a UI step) and retry.

# Evidence

error progression observed on two connections (2026-08-20)[^evidence]

[^evidence]: Field evidence
