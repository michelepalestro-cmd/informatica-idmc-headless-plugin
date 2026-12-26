---
type: "IDMC Lesson"
title: "Without a data steward, a rule is finished only when a problem has an outcome that happens by itself"
description: "List every problem with where it is caught and what then happens: refuse the value so the next source wins, correct it with a known factor, keep it in the history but out of use, or hold the record back and try it again…"
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-165"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Without a data steward, a rule is finished only when a problem has an outcome that happens by itself

List every problem with where it is caught and what then happens: refuse the value so the next source wins, correct it with a known factor, keep it in the history but out of use, or hold the record back and try it again on every load. A bare flag is not an outcome. When two values contradict each other, use a third fact to decide which is refused (area against lot: does the area fit the number of rooms?). Unclear cases become a new tested rule, not a review queue. Test with planted faults and compare each output with separate code.

# Evidence

7 mismatch rules with outcomes in one mapping: 20,047 of 20,047 rows equal to separate code (2026-12-25)[^evidence]

[^evidence]: Field evidence
