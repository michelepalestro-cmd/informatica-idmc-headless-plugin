---
type: "IDMC Lesson"
title: "Model hygiene for a new business entity: types, keys, sentinels, a one-row canary"
description: "Map warehouse types deliberately (Float64 to Double, integers to Integer, Date32 to Date, DateTime64 to Date Time with milliseconds, money to Decimal, codes with leading zeros to Text)."
tags: ["mdm", "recipe"]
x-idmc-id: "L-MDM-046"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-03"}]
stale_after: "2026-12-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Model hygiene for a new business entity: types, keys, sentinels, a one-row canary

Map warehouse types deliberately (Float64 to Double, integers to Integer, Date32 to Date, DateTime64 to Date Time with milliseconds, money to Decimal, codes with leading zeros to Text). Do not attach a key-format validator to an id whose shape differs by source. Null out sentinel defaults (for example 'unknown', 'other') on extract. There is no field-schema list verb, so ingest one real record and read it back to prove that the UI-authored field names match the code's field map before any bulk load.

# Evidence

design guidance from an adversarially reviewed plan (2026-08-03); not executed end to end [plan][^evidence]

[^evidence]: Field evidence
