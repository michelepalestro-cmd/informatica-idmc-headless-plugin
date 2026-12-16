---
type: "IDMC Lesson"
title: "Delete shadow and parity copies right after the proof"
description: "Unscheduled shadow tasks, duplicate tasks writing an unused dataset, and stray samples stay in the org long after the parity test."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-148"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete shadow and parity copies right after the proof

Unscheduled shadow tasks, duplicate tasks writing an unused dataset, and stray samples stay in the org long after the parity test. They inflate the design, confuse audits and the catalog, and make cleanup risky later. Delete them right after the comparison, with an export backup first.

# Evidence

46 unscheduled shadow tasks, duplicate landing tasks and a stray sample pruned (160 → 94 tasks, export backup first)[^evidence]

[^evidence]: Field evidence
