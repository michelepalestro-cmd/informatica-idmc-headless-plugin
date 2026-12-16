---
type: "IDMC Lesson"
title: "Target write options go in $Target$.oprRuntimeAttrs; runtimeAttrs is ignored"
description: "In a task over a Copy Data template, BigQuery write options are read from `$Target$.oprRuntimeAttrs`, e.g."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-048"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Target write options go in $Target$.oprRuntimeAttrs; runtimeAttrs is ignored

In a task over a Copy Data template, BigQuery write options are read from `$Target$.oprRuntimeAttrs`, e.g. `{"writeMode":"Bulk","writeDisposition":"Write truncate"}`. Values placed in `runtimeAttrs` are silently ignored for BigQuery; JDBC V2 targets use `runtimeAttrs` for "Pre SQL" ([L-CDI-171](../cdi/L-CDI-171.md)).

# Evidence

truncation was honoured only after the attributes moved[^evidence]

[^evidence]: Field evidence
