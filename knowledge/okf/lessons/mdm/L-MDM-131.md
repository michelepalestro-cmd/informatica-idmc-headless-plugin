---
type: "IDMC Lesson"
title: "An event dedupe key on (date, amount) drops most events from sources that publish month-level dates and rounded amounts"
description: "A same-date, same-amount guard meant to collapse fan-out duplicates would have removed 30-85 % of the events from sources that record only the month and round the amount, because many genuinely different events share bo…"
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-131"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-18"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An event dedupe key on (date, amount) drops most events from sources that publish month-level dates and rounded amounts

A same-date, same-amount guard meant to collapse fan-out duplicates would have removed 30-85 % of the events from sources that record only the month and round the amount, because many genuinely different events share both. Measure each source's date precision and amount rounding before choosing a dedupe key, carry a date-precision code, and apply coarse keys only to sources whose dates are day-precise.

# Evidence

a production mastering build, 2026-10: measured per source family on recorded transaction events[^evidence]

[^evidence]: Field evidence
