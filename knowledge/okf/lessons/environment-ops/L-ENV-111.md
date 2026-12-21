---
type: "IDMC Lesson"
title: "A planned teardown never ran because its auto-delete schedule was disabled, and a small budget never fired because budgets alert on recorded spend"
description: "A trial environment meant to delete itself before the trial ended was still present weeks later: its kill schedule had been found disabled and was never re-enabled, and the small budget meant as a backstop had recorded…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-111"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-27"}]
stale_after: "2027-02-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A planned teardown never ran because its auto-delete schedule was disabled, and a small budget never fired because budgets alert on recorded spend

A trial environment meant to delete itself before the trial ended was still present weeks later: its kill schedule had been found disabled and was never re-enabled, and the small budget meant as a backstop had recorded $0 so it could not trigger. Budgets are alerts on billed spend (which can lag or exclude the meter you care about), not caps. Verify auto-delete schedules are enabled and have actually run, and keep a dated teardown item on the tracker as the real backstop.

# Evidence

Auto-delete schedule disabled; $10 budget recorded $0; resource groups deleted manually on review (2026-10-27)[^evidence]

[^evidence]: Field evidence
