---
type: "IDMC Lesson"
title: "Mass Ingestion is metered by data moved, so agent tuning cuts its IPUs only by avoiding failed re-runs"
description: "When a customer's IPU growth comes from Mass Ingestion, Secure Agent tuning (memory, per-job heap, parallel tasks, cores, write batch size, a dedicated host) makes loads faster and more reliable, but consumption is mete…"
tags: ["ipu-licensing", "fact"]
x-idmc-id: "L-IPU-063"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-10"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-10"}]
stale_after: "2027-03-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Mass Ingestion is metered by data moved, so agent tuning cuts its IPUs only by avoiding failed re-runs

When a customer's IPU growth comes from Mass Ingestion, Secure Agent tuning (memory, per-job heap, parallel tasks, cores, write batch size, a dedicated host) makes loads faster and more reliable, but consumption is metered per GB moved for loads and per million rows for CDC, not per runtime hour. Savings come mainly from moving less data: CDC after the initial load, only the tables and columns used, schedules matched to freshness needs, no duplicate tasks, and filtering archive rows at source. Ask for the task list with GB or rows per run before sizing an increase. Refines [L-IPU-003](../ipu-licensing/L-IPU-003.md).

# Evidence

Customer review framing prepared 2026-11-10; metering per the published consumption table[^evidence]

[^evidence]: Field evidence
