---
type: "IDMC Lesson"
title: "Snowflake views written as SELECT * (or X.*) break with 'declared N column(s), but view query produces M column(s)' when an underlying table or view gains columns"
description: "Snowflake records the column count of a SELECT * view when it is created."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-097"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Snowflake views written as SELECT * (or X.*) break with 'declared N column(s), but view query produces M column(s)' when an underlying table or view gains columns

Snowflake records the column count of a SELECT * view when it is created. After ALTER TABLE ... ADD COLUMN (or recreating an upstream view with more columns) the view fails to compile, and every view built on it fails too. Recreate the * views right after the change (same text) and check every dependent view with one SELECT; better, give views that other teams build on an explicit column list. In a multi-column ADD COLUMN IF NOT EXISTS, the IF NOT EXISTS covers only the first column: use one statement per column to stay re-runnable.

# Evidence

One live schema change on a Snowflake trial account: 7 dependent views failed until recreated; re-runnable DDL tested on scratch objects.[^evidence]

[^evidence]: Field evidence
