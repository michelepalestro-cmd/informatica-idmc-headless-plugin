---
type: "IDMC Lesson"
title: "BigQuery time travel reaches back about 7 days: start snapshot tasks early"
description: "To backfill a daily snapshot table from history, `FOR SYSTEM_TIME AS OF` reaches back only about 168 hours, and tables recreated in between cannot be read at older times."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-161"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# BigQuery time travel reaches back about 7 days: start snapshot tasks early

To backfill a daily snapshot table from history, `FOR SYSTEM_TIME AS OF` reaches back only about 168 hours, and tables recreated in between cannot be read at older times. Start daily snapshot tasks early, in append mode.

# Evidence

a partial backfill; days older than the window could not be rebuilt[^evidence]

[^evidence]: Field evidence
