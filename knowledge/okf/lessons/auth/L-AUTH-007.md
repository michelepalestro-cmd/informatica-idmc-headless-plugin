---
type: "IDMC Lesson"
title: "A 200 carrying the identity-service login page means wrong plane, wrong header or an expired session"
description: "Some gateways answer an unauthenticated or wrong-plane request with HTTP 200 and the identity-service login page (the SPA shell)."
tags: ["auth", "error", "HTTP 200"]
x-idmc-id: "L-AUTH-007"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A 200 carrying the identity-service login page means wrong plane, wrong header or an expired session

Some gateways answer an unauthenticated or wrong-plane request with HTTP 200 and the identity-service login page (the SPA shell). It appeared on FRS and runtime-selection routes sent `INFA-SESSION-ID` instead of `IDS-SESSION-ID`, on `POST /api/v2/miTask`, on `<pod>.<domain>/saas/mftsaas/api/v1/`, on 6 of 26 Database Ingestion deploy probes, and on v2 calls made with a stale `icSessionId`. Treat any 200 whose body starts with `<` or whose Content-Type is HTML as a failure; a session helper should drop its cache and log in exactly once more.

# Evidence

6 of 26 probe results were fake 200s (2026-09-22); login HTML from FRS/selections with INFA-SESSION-ID (2026-09-28); the HTML-200 re-login fix in a helper (2026-06-27)[^evidence]

[^evidence]: Field evidence
