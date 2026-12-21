---
type: "IDMC Lesson"
title: "Value-less template parameters need uiProperties.required=false and placeholder values"
description: "On a task over `dsst__copy_data_new_tgt`, value-less STRING parameters such as `$p_tgt_excluded_fields$` and `$p_filter_src$` without a `uiProperties.required` key are treated as required, and the task is rejected with…"
tags: ["cdi", "gotcha", "APP_13506", "APP_13507"]
x-idmc-id: "L-CDI-047"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Value-less template parameters need uiProperties.required=false and placeholder values

On a task over `dsst__copy_data_new_tgt`, value-less STRING parameters such as `$p_tgt_excluded_fields$` and `$p_filter_src$` without a `uiProperties.required` key are treated as required, and the task is rejected with `APP_13506`/`APP_13507`. Set `uiProperties.required="false"` and placeholders (`$p_filter_src$=TRUE`, `$p_tgt_excluded_fields$=NONE`). `errc=-1` under `schemaMode:"async"` means validation was deferred, not failed; `valid=true` is authoritative.

# Evidence

task create + validate returned `valid=True` and ran on the agent[^evidence]

[^evidence]: Field evidence
