---
type: "IDMC Lesson"
title: "One source feeding both sides of a Joiner hangs with no error"
description: "Never let one source feed a Joiner's master and also (directly or downstream) its detail: the session hangs forever with no error."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-106"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One source feeding both sides of a Joiner hangs with no error

Never let one source feed a Joiner's master and also (directly or downstream) its detail: the session hangs forever with no error. When two branches of the same pipeline must meet in a Joiner, set "Sorted Input" on the Joiner and put Sorters on both branches. Without that, the import itself fails ("Choose sorted input for <JNR> to join data from the same source").

# Evidence

a hung parity run had to be stopped; the rebuilt mapping passed[^evidence]

[^evidence]: Field evidence
