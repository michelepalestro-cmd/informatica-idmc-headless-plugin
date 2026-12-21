---
type: "IDMC Lesson"
title: "Ignore the links in CAI publish responses: they use http:// and a different path (ICAI-41690)"
description: "The 202 from `POST .../active-bpel/asset/v1/publish` and the status responses carry `links.self`/`links.status` such as `http://<pod>-cai.<domain>.informaticacloud.com/active-bpel/public/api/cai/v1/asset/v1/publish/<job…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-166"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Ignore the links in CAI publish responses: they use http:// and a different path (ICAI-41690)

The 202 from `POST .../active-bpel/asset/v1/publish` and the status responses carry `links.self`/`links.status` such as `http://<pod>-cai.<domain>.informaticacloud.com/active-bpel/public/api/cai/v1/asset/v1/publish/<jobId>/Status` - plain http (known vendor bug ICAI-41690) and a `/active-bpel/public/api/cai/v1/...` prefix. Build the status URL yourself from `data.id`: `GET https://<pod>-cai.<domain>.../active-bpel/asset/v1/publish/<jobId>/Status` (or `/unpublish/<jobId>/Status`). The status response's `data.type` is `publishStatus`, not `publish`.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
