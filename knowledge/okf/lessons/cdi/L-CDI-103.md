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

- Conditionals: `IIF(ISNULL(x), 'INSERT', x)`. `IIF` is the ternary and `DECODE` the switch. An empty string is not NULL. - Current time: `SYSTIMESTAMP()`. - Concatenation: `||`. A NULL operand is treated as empty text; the result is NULL only when every operand is NULL ([L-CDI-212](../cdi/L-CDI-212.md)), unlike SQL `||` in most databases. - Date math: `ADD_TO_DATE($$LOAD_DATE, 'DD', -1)` (`DATEADD` is SQL Server syntax). Date key: `TO_INTEGER(TO_CHAR(d,'YYYYMMDD'))` (there is no `TO_NUMBER`). - `$$NAME` is a runtime parameter from a parameter set; `$NAME` is a system variable. Never hardcode dates, paths or connection names.

# Evidence

The expression functions in this lesson (IIF, DECODE, ISNULL, ADD_TO_DATE, TO_INTEGER, TO_CHAR, MD5, LTRIM/RTRIM) ran in the generator's retail suite against independent queries (toolkit/mapgen/docs/RETAIL_SUITE.md); the || NULL rule is the field observation of L-CDI-212. Corrected from an earlier third-party reference that used the SQL-only DATEADD and TO_NUMBER and said a NULL operand makes || NULL[^evidence]

[^evidence]: Field evidence
