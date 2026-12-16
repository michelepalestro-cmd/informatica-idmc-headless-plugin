---
type: "IDMC Lesson"
title: "v3 export: start, poll, download"
description: "`POST https://<pod>.<domain>.informaticacloud.com/saas/public/core/v3/export` with header `INFA-SESSION-ID` and body `{\"name\":\"<name>\",\"objects\":[{\"id\":\"<frsGuid>\",\"includeDependencies\":true}]}` returns 200 with the exp…"
tags: ["migration", "route"]
x-idmc-id: "L-MIG-003"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 export: start, poll, download

`POST https://<pod>.<domain>.informaticacloud.com/saas/public/core/v3/export` with header `INFA-SESSION-ID` and body `{"name":"<name>","objects":[{"id":"<frsGuid>","includeDependencies":true}]}` returns 200 with the export job `id`. Poll `GET /public/core/v3/export/<id>` (add `?expand=objects` for per-object state) until `status.state` is SUCCESSFUL ('Export completed successfully'), then download `GET /public/core/v3/export/<id>/package` with `Accept: application/zip`. An export is read-only for the source; a 194-object scope with dependencies gave 223 objects (a 616 KB zip) in about 20 s. Supersedes [L-MIG-070](../migration/L-MIG-070.md).

# Evidence

export SUCCESSFUL with 0 missing references across 223 objects (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MIG-070](../migration/L-MIG-070.md)
