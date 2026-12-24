---
type: "IDMC Lesson"
title: "MDM has one source ranking per field, with no exception by record type: let a failing quality rule lower the bad value"
description: "A field cannot prefer source A for one kind of record and source B for another."
tags: ["mdm", "law"]
x-idmc-id: "L-MDM-143"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM has one source ranking per field, with no exception by record type: let a failing quality rule lower the bad value

A field cannot prefer source A for one kind of record and source B for another. Write a quality rule that takes the record type as a second input and fails a value that is impossible for that type; the failed value ranks lower and the next source wins.

# Evidence

Ranking model read; four sources with bad values in the best source: 10 of 10 fields took the next source (2026-12-23). Rules by type tested outside MDM only (2026-12-24)[^evidence]

[^evidence]: Field evidence
