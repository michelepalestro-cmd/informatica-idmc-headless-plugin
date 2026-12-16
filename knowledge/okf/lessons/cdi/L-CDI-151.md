---
type: "IDMC Lesson"
title: "Retire or retarget load tasks before turning their target tables into views"
description: "If you replace a warehouse table with a same-name view (e.g."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-151"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Retire or retarget load tasks before turning their target tables into views

If you replace a warehouse table with a same-name view (e.g. to switch consumers to a streaming source), every IDMC task still loading that table fails on each run. Stop or retarget the lane first (schedule end, taskflow removal), and keep the old table as a renamed history table for the view to union.

# Evidence

a 5-minute lane failed on every run until its schedule was really stopped[^evidence]

[^evidence]: Field evidence
