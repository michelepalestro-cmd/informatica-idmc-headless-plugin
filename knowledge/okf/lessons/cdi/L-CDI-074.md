---
type: "IDMC Lesson"
title: "UI_10612 without day flags on an hourly schedule; UI_10621 off a 5-minute boundary"
description: "`POST /api/v2/schedule` with `interval:\"Hourly\"` fails with `UI_10612` unless the day-of-week flags (`mon`…`sun`) are set."
tags: ["cdi", "error", "UI_10612", "UI_10621"]
x-idmc-id: "L-CDI-074"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# UI_10612 without day flags on an hourly schedule; UI_10621 off a 5-minute boundary

`POST /api/v2/schedule` with `interval:"Hourly"` fails with `UI_10612` unless the day-of-week flags (`mon`…`sun`) are set. The start minute must be on a 5-minute boundary, otherwise `UI_10621`.

# Evidence

UI_10612 without the flags, created with them; UI_10621 on an off-boundary minute[^evidence]

[^evidence]: Field evidence
