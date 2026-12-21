---
type: "IDMC Lesson"
title: "v2 schedule update: interval is the unit, frequency is the number"
description: "On `POST /api/v2/schedule/<id>`, `interval` takes the unit ('Minutely', 'Hourly', 'Daily', 'Weekly', 'Monthly') and `frequency` the repeat count (for example `Hourly` + 6 = every 6 hours)."
tags: ["cdi", "gotcha", "403", "UI_10622"]
x-idmc-id: "L-CDI-195"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 schedule update: interval is the unit, frequency is the number

On `POST /api/v2/schedule/<id>`, `interval` takes the unit ('Minutely', 'Hourly', 'Daily', 'Weekly', 'Monthly') and `frequency` the repeat count (for example `Hourly` + 6 = every 6 hours). Swapping them returns 403 `UI_10622` 'Interval is not valid', and a string frequency returns 400. Send the full object you read (drop create/update stamps), then read it back. Tasks keep their bindings.

# Evidence

403 UI_10622 when swapped, then 200 with read-back for three schedules (2026-09-30)[^evidence]

[^evidence]: Field evidence
