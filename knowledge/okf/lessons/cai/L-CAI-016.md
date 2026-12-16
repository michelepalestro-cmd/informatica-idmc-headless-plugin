---
type: "IDMC Lesson"
title: "Clone a process with its connection and connector through v3 export and import"
description: "`POST /public/core/v3/export` with `{\"name\":\"<n>\",\"objects\":[{\"id\":\"<objectId>\",\"includeDependencies\":true}]}`, poll `GET /public/core/v3/export/<id>`, then download `GET /public/core/v3/export/<id>/package`."
tags: ["cai", "overturned"]
x-idmc-id: "L-CAI-016"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Clone a process with its connection and connector through v3 export and import

`POST /public/core/v3/export` with `{"name":"<n>","objects":[{"id":"<objectId>","includeDependencies":true}]}`, poll `GET /public/core/v3/export/<id>`, then download `GET /public/core/v3/export/<id>/package`. The zip holds `<name>.PROCESS.xml`, `.AI_CONNECTION.xml` and `.AI_SERVICE_CONNECTOR.xml` under `Explore/<project>/<folder>/`. Edit, recompute the changed files' SHA-256 lines in `exportPackage.chksum`, upload with `POST /public/core/v3/import/package` (multipart field `package`), start with `POST /public/core/v3/import/<jobId>`, poll to SUCCESSFUL, then publish: the import publishes nothing. To reach a different REST provider, clone the app connection with a new base URL. Needs the migration (export/import) role. Supersedes [L-CAI-101](../cai/L-CAI-101.md).

# Evidence

clone imports SUCCESSFUL with checksumValid true (2026-07-04 and 2026-09-22); clones published and served (2026-09-24)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-101](../cai/L-CAI-101.md)
