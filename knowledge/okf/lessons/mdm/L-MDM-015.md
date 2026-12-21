---
type: "IDMC Lesson"
title: "Calling MDM services from the console page context is blocked: use REST from outside or drive the UI"
description: "Direct calls to MDM job, process-template or license services from a page context redirect (302) to an internal host and are blocked by the page's CSP (`connect-src 'self'`) and missing X-INFA and CSRF headers."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-015"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Calling MDM services from the console page context is blocked: use REST from outside or drive the UI

Direct calls to MDM job, process-template or license services from a page context redirect (302) to an internal host and are blocked by the page's CSP (`connect-src 'self'`) and missing X-INFA and CSRF headers. UI clicks were the reliable path for MDM job operations.

# Evidence

302 plus a CSP block (2026-07-06)[^evidence]

[^evidence]: Field evidence
