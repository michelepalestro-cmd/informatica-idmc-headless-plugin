---
type: "IDMC Lesson"
title: "Constraints added to a target in the middle of a load reject rows that loaded fine an hour earlier, and the earlier rows were never checked"
description: "A session added four CHECK constraints (state, year built, living area, geo shape) to a migration target while IDMC lanes were loading; later batches started failing with code 469 on rows of the same shape that had load…"
tags: ["migration", "gotcha", "469"]
x-idmc-id: "L-MIG-090"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Constraints added to a target in the middle of a load reject rows that loaded fine an hour earlier, and the earlier rows were never checked

A session added four CHECK constraints (state, year built, living area, geo shape) to a migration target while IDMC lanes were loading; later batches started failing with code 469 on rows of the same shape that had loaded before, and every row loaded earlier was never checked against the new rules. Freeze the target DDL for the duration of a load; if a rule must be added, add it before the first batch or run it as a DQ check (an IDMC rule specification or a scoring mapping) over the whole table afterwards, not as a constraint mid-load.

# Evidence

4 constraints at 23:35Z; one lane failed code 469 on a payload checksum constraint (2026-10-31/11-01)[^evidence]

[^evidence]: Field evidence
