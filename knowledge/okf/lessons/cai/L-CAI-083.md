---
type: "IDMC Lesson"
title: "Near-real-time SaaS upserts: database trigger, NOTIFY, a thin relay, then a CAI process"
description: "An AFTER INSERT/UPDATE trigger builds the payload in the CAI input shape and fires `pg_notify('<channel>', payload)`; a small relay LISTENs and posts each event to the matching CAI upsert process."
tags: ["cai", "process"]
x-idmc-id: "L-CAI-083"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Near-real-time SaaS upserts: database trigger, NOTIFY, a thin relay, then a CAI process

An AFTER INSERT/UPDATE trigger builds the payload in the CAI input shape and fires `pg_notify('<channel>', payload)`; a small relay LISTENs and posts each event to the matching CAI upsert process. Retry after 3, 6 and 12 s on retryable SaaS answers (parent not landed yet, DUPLICATE_VALUE, UNABLE_TO_LOCK_ROW, REQUEST_LIMIT, 5xx) and skip events beyond a burst limit (for example 200 per 300 s), because the scheduled batch reconciles anyway. Keep the business rule in the trigger (for example emit only after a fee has settled) and the SaaS logic in CAI.

# Evidence

database write to CRM in 1.35 s (2026-09-25); reconciliation matched 47 and 126 records (2026-09-28)[^evidence]

[^evidence]: Field evidence
