---
type: "IDMC Lesson"
title: "Export-to-Git from inside CAI: package as attachment, base64, Git contents API"
description: "The vendor's sample 'SCM Export to Git' process logs in (`POST <host>/saas/public/core/v3/login`), resolves paths with `POST /public/core/v3/lookup`, starts `POST /public/core/v3/export`, polls `GET /public/core/v3/expo…"
tags: ["cai", "pattern"]
x-idmc-id: "L-CAI-183"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Export-to-Git from inside CAI: package as attachment, base64, Git contents API

The vendor's sample 'SCM Export to Git' process logs in (`POST <host>/saas/public/core/v3/login`), resolves paths with `POST /public/core/v3/lookup`, starts `POST /public/core/v3/export`, polls `GET /public/core/v3/export/<id>` with a 5 s Wait plus a retry counter, downloads `GET /public/core/v3/export/<id>/package` into an attachment field, converts it with `sff:getBase64FromAttachment($output.<attachment>)` and commits it through a Git 'create a file' contents call, then logs out. The companion 'SCM Import from Git' reverses it with `POST /public/core/v3/import/package` and `POST /public/core/v3/import/<id>`. It needs no agent, but packages over the Cloud Server's 5 MB limit will not fit.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
