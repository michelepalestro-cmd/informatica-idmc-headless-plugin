---
type: "IDMC Lesson"
title: "Classification Promotion job on the ccgf-api host (browser-captured once)"
description: "The UI promoted classifications with `POST https://ccgf-api.<domain>.informaticacloud.com/ccgf-orchestration-management-api-server/api/v1/management/job` with type 'Classification Promotion', which returned 200 + jobId;…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-063"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Classification Promotion job on the ccgf-api host (browser-captured once)

The UI promoted classifications with `POST https://ccgf-api.<domain>.informaticacloud.com/ccgf-orchestration-management-api-server/api/v1/management/job` with type 'Classification Promotion', which returned 200 + jobId; the undo was `POST .../ccgf-contentv2/api/v1/publish` with curationStatus REJECTED. It was seen once, from an authenticated browser session; the body is not recorded, it was never re-proven headless, and a same-day browser check of another tenant found only Dismiss ([L-CDGC-061](../cdgc/L-CDGC-061.md)). Earlier 404s on idmc-api were on the wrong host.

# Evidence

200 + jobId once (2026-07-09); conflicting UI observation the same day[^evidence]

[^evidence]: Field evidence
