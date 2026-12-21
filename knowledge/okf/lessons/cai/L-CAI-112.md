---
type: "IDMC Lesson"
title: "A real-time CRM contact is not created when the onboarding decision process returns REVIEW, and the batch sync then holds the record too"
description: "When a sign-up's onboarding decision process decides REVIEW (for example because the record fails a data-quality rule such as a phone with the wrong number of digits), the real-time process that creates the CRM contact…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-112"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A real-time CRM contact is not created when the onboarding decision process returns REVIEW, and the batch sync then holds the record too

When a sign-up's onboarding decision process decides REVIEW (for example because the record fails a data-quality rule such as a phone with the wrong number of digits), the real-time process that creates the CRM contact does not run. The batch reverse-ETL that later upserts golden records to the CRM sends only rows whose DQ flag is valid, so the person exists in the warehouse golden table and nowhere in the CRM. This is the DQ gate working, not a sync gap: do not force the write; label such rows 'held by DQ gate' in reconciliation reports, and let a corrected profile flow through the next customers lane.

# Evidence

1 sign-up with an 8-digit phone: warehouse golden 1, CRM 0; onboarding decision REVIEW[^evidence]

[^evidence]: Field evidence
