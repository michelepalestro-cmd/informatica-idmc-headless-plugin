---
type: "IDMC Lesson"
title: "v3 import upload: multipart/form-data with one part named `package`"
description: "`POST /public/core/v3/import/package` with `Content-Type: multipart/form-data; boundary=<b>` and one part `Content-Disposition: form-data; name=\"package\"; filename=\"pkg.zip\"` (part type `application/zip`) returns 200 `{…"
tags: ["migration", "route"]
x-idmc-id: "L-MIG-008"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 import upload: multipart/form-data with one part named `package`

`POST /public/core/v3/import/package` with `Content-Type: multipart/form-data; boundary=<b>` and one part `Content-Disposition: form-data; name="package"; filename="pkg.zip"` (part type `application/zip`) returns 200 `{"jobId":"<id>","checksumValid":true}` in state NOT_STARTED: staged, not committed. `checksumValid:false` means the checksum file does not match the zip.

# Evidence

uploads accepted with checksumValid true (2026-07-06 to 2026-09-29)[^evidence]

[^evidence]: Field evidence
