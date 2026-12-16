---
type: "IDMC Lesson"
title: "Informatica expression idioms are not SQL"
description: "- Conditionals: `IIF(ISNULL(x), 'INSERT', x)`."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-103"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Informatica expression idioms are not SQL

- Conditionals: `IIF(ISNULL(x), 'INSERT', x)`. `IIF` is the ternary and `DECODE` the switch. An empty string is not NULL. - Current time: `SYSTIMESTAMP()`. - Concatenation: `||`. A NULL operand makes the result NULL. - Date math: `DATEADD(DAY, -1, $$LOAD_DATE)`. Date key: `TO_NUMBER(TO_CHAR(d,'YYYYMMDD'))`. - `$$NAME` is a runtime parameter from a parameter set; `$NAME` is a system variable. Never hardcode dates, paths or connection names.

# Evidence

Documented, not live-proven: a third-party reference implementation; not live-probed; function availability across licence tiers unverified[^evidence]

[^evidence]: Field evidence
