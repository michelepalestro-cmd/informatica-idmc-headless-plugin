---
type: "IDMC Lesson"
title: "Databricks target full reload: set writeDisposition Truncate in the writer attributes; the truncate flag, Pre SQL and create-at-runtime all append"
description: "A Databricks target with the mapping's truncate flag, a TRUNCATE in Pre SQL or other operation attributes still appended on every run, and a target created at run time also appends on reruns (L-CDI-166)."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-248"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Databricks target full reload: set writeDisposition Truncate in the writer attributes; the truncate flag, Pre SQL and create-at-runtime all append

A Databricks target with the mapping's truncate flag, a TRUNCATE in Pre SQL or other operation attributes still appended on every run, and a target created at run time also appends on reruns ([L-CDI-166](../cdi/L-CDI-166.md)). Put `writeDisposition` = `Truncate` in the target adapter's operation and runtime attributes (generated IMF: `oprRuntimeAttributes` and `runtimeAttributes`, the same pair as the Snowflake presql fix, [L-CONN-106](../connections/L-CONN-106.md)); reruns then replaced the table. Count rows after the second run, because an appending target looks right after the first. Refines [L-CDI-166](../cdi/L-CDI-166.md).

# Evidence

Reruns of two tasks kept 5 and 3 rows with writeDisposition Truncate; earlier runs had appended (2026-10-10, 2026-10-16)[^evidence]

[^evidence]: Field evidence
