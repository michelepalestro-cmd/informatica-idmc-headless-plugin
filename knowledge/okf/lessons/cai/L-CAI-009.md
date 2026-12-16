---
type: "IDMC Lesson"
title: "List CAI assets with their publication status"
description: "`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/asset/v1/status?MimeType=<process|screenflow|connection>` lists assets of a MIME type with their publication status (published, unpublished, out-of-date);…"
tags: ["cai", "route"]
x-idmc-id: "L-CAI-009"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# List CAI assets with their publication status

`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/asset/v1/status?MimeType=<process|screenflow|connection>` lists assets of a MIME type with their publication status (published, unpublished, out-of-date); the Invoke guide also documents a `PublicationStatus=` filter. Use it to find assets edited after their last publish and to make a publish driver idempotent.

# Evidence

200 live with the MimeType filter (2026-07-25); PublicationStatus filter documented, not exercised[^evidence]

[^evidence]: Field evidence
