---
type: "IDMC Lesson"
title: "Expression OUTPUT ports cannot reference other OUTPUT ports"
description: "In an Expression transformation, an OUTPUT port's expression cannot use another OUTPUT port: put intermediate values in VARIABLE ports."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-105"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Expression OUTPUT ports cannot reference other OUTPUT ports

In an Expression transformation, an OUTPUT port's expression cannot use another OUTPUT port: put intermediate values in VARIABLE ports. To put an apostrophe inside a string literal, concatenate `CHR(39)` (`'...' || CHR(39) || '...'`).

# Evidence

consolidated-mapping build notes[^evidence]

[^evidence]: Field evidence
