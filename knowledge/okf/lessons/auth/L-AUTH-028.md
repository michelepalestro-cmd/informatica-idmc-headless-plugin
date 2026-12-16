---
type: "IDMC Lesson"
title: "A JWT expires 30 minutes after it is granted; re-mint it from the cached session"
description: "The vendor documents that the access token expires 30 minutes after the initial grant and must be regenerated."
tags: ["auth", "law"]
x-idmc-id: "L-AUTH-028"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-08-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-03"}]
stale_after: "2026-12-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A JWT expires 30 minutes after it is granted; re-mint it from the cached session

The vendor documents that the access token expires 30 minutes after the initial grant and must be regenerated. Re-mint it from the cached session (about 0.5 s, no password) when it is older than about 25 minutes or on any 401, instead of logging in again. Sizing example: 98,115 sequential writes at about 10 per second take about 2.7 h, so a token minted once covers only about 18% of the run.

# Evidence

Vendor Address Verification API guide p.9; bulk-ingest design review (2026-08-03)[^evidence]

[^evidence]: Field evidence
