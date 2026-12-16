---
type: "IDMC Lesson"
title: "A reverse-ETL guard trigger that never blanks a governed field must still allow an explicit clear"
description: "A database trigger on reverse-ETL targets that reverts any NULL written over a non-NULL value protects governed fields from a broken upstream load, but it also reverts legitimate business clears (for example a cancellat…"
tags: ["cdi", "pattern"]
x-idmc-id: "L-CDI-209"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A reverse-ETL guard trigger that never blanks a governed field must still allow an explicit clear

A database trigger on reverse-ETL targets that reverts any NULL written over a non-NULL value protects governed fields from a broken upstream load, but it also reverts legitimate business clears (for example a cancellation that empties a plan or status field), so the CRM and downstream syncs keep the old value. Let the application opt in per transaction: it runs `SET LOCAL <namespace>.allow_clear = 'on'` only for an explicit clear, and the trigger returns NEW unchanged when `current_setting('<namespace>.allow_clear', true) = 'on'`. IDMC writes never set it, so they stay guarded. Test it in a rolled-back transaction: without the flag a NULL is reverted, with it the NULL lands, and the flag is gone after commit.

# Evidence

Stale-value drift 68 -> 0 after a backfill; CRM versus source mismatches 3 -> 0 of 721 linked records; guard behaviour tested in a rolled-back transaction[^evidence]

[^evidence]: Field evidence
