---
type: "IDMC Lesson"
title: "Amazon S3 v2 connection body quirks"
description: "`instanceName` must be the display string `Amazon S3 v2` (not a GUID), `connParams.FolderPath` is the bucket name and the top-level `folderPath` is `/`."
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-069"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Amazon S3 v2 connection body quirks

`instanceName` must be the display string `Amazon S3 v2` (not a GUID), `connParams.FolderPath` is the bucket name and the top-level `folderPath` is `/`. With that body `POST /api/v2/connection` returned 200 and DELETE removed it cleanly.

# Evidence

200 create and clean delete (2026-07-04/09)[^evidence]

[^evidence]: Field evidence
