---
type: "IDMC Lesson"
title: "Audit logs: v3 securityLog is canonical; the v2 audit resources vary by org"
description: "`GET /public/core/v3/securityLog?limit=N` (N from 100 to 1,000) is the canonical audit log (200)."
tags: ["auth", "route", "404"]
x-idmc-id: "L-AUTH-075"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Audit logs: v3 securityLog is canonical; the v2 audit resources vary by org

`GET /public/core/v3/securityLog?limit=N` (N from 100 to 1,000) is the canonical audit log (200). `GET /api/v2/loginAudit` answered only on a parent or standalone org (404 on a sub-org). `GET /api/v2/auditlog` is disputed: one table records 404 ("superseded by securityLog") and another records it live on both orgs probed; it also did not record a job-cap change.

# Evidence

Conflicting live records (2026-07-25/26); no cap-change entry (2026-09-28)[^evidence]

[^evidence]: Field evidence
