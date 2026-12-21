---
type: "IDMC Lesson"
title: "A post-only-valid task with truncateTarget=true on a system-of-record table is a wipe risk"
description: "A task that posts validated rows into a system-of-record table (e.g."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-169"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A post-only-valid task with truncateTarget=true on a system-of-record table is a wipe risk

A task that posts validated rows into a system-of-record table (e.g. accounts receivable) with `truncateTarget=true` may empty that table on the next run, including a run over an almost-empty file. Use Insert or Upsert without truncate, and make postings idempotent in the database: a `BEFORE INSERT` trigger that skips a row whose business key already exists.

# Evidence

a flagged configuration on an accounting table (an open risk, not an observed wipe)[^evidence]

[^evidence]: Field evidence
