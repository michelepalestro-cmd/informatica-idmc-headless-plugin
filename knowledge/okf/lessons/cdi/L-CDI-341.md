---
type: "IDMC Lesson"
title: "A Router is not CASE or elif: a row goes to every group whose condition it meets"
description: "A row that meets several Router group conditions is passed on several times, once per group, so a word-for-word translation of CASE or if / elif / else can duplicate rows without an error."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-341"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Router is not CASE or elif: a row goes to every group whose condition it meets

A row that meets several Router group conditions is passed on several times, once per group, so a word-for-word translation of CASE or if / elif / else can duplicate rows without an error. Write conditions that exclude each other, or compute one branch number first with DECODE(TRUE, ...) and use one group per number. Rows that meet no condition go to the default group, and are dropped when that group is not connected. Two related differences from code: the Joiner never matches NULL to NULL, unlike pandas merge, and RANKINDEX gives ties the same number and skips the next (1, 1, 3), so RANKINDEX = 1 can return two rows.

# Evidence

Data Integration help: Router groups, Join condition, Rank fields (read 26 December 2026) [doc]; overlapping Router groups ran on purpose in the generator's SCD2 example[^evidence]

[^evidence]: Field evidence
