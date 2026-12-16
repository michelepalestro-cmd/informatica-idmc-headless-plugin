---
type: "IDMC Lesson"
title: "Rewrite synthetic history consistently"
description: "When a synthetic-data generator's rule was wrong and history must be corrected, regenerate the affected rows with the generator's current rule seeded by the row id (deterministic), update every linked record (payments,…"
tags: ["claude-method", "recipe"]
x-idmc-id: "L-METHOD-110"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rewrite synthetic history consistently

When a synthetic-data generator's rule was wrong and history must be corrected, regenerate the affected rows with the generator's current rule seeded by the row id (deterministic), update every linked record (payments, ledger pairs) in the same transaction, keep status, timestamps and keys unchanged, take a dump and an undo SQL first, and verify the reconciliations (payments equal ledger, debits equal credits) afterwards.

# Evidence

0 payment/order mismatches and balanced ledgers after re-pricing 514 rows[^evidence]

[^evidence]: Field evidence
