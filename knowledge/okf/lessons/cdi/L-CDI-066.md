---
type: "IDMC Lesson"
title: "Verify the production scheduler really calls IDMC; keep the legacy path behind a default-off flag"
description: "A pipeline can pass every on-demand IDMC run while production output still comes from legacy code on a cron."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-066"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Verify the production scheduler really calls IDMC; keep the legacy path behind a default-off flag

A pipeline can pass every on-demand IDMC run while production output still comes from legacy code on a cron. Inspect the live scheduler and the driver it calls, and cross-check activity-log run counts, before claiming "runs on IDMC". When IDMC becomes the sole engine, fail loudly on IDMC errors, keep the old runner only behind a default-off emergency flag, and banner the old SQL as superseded.

# Evidence

a production cron still ran the retired SQL every 15 minutes while every on-demand IDMC run was green[^evidence]

[^evidence]: Field evidence
