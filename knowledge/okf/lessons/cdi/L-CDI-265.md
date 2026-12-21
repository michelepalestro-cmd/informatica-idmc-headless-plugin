---
type: "IDMC Lesson"
title: "$CurrentTaskId and $CurrentRunId are substituted inside expression literals; an in-out parameter is not"
description: "`'run/' || '$CurrentTaskId' || '/' || '$CurrentRunId'` in an Expression and the same tokens in a custom query arrive as the v2 task id and the numeric run id, so every row can carry real run lineage without hard-coded i…"
tags: ["cdi", "works"]
x-idmc-id: "L-CDI-265"
x-idmc-kind: "WORKS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# $CurrentTaskId and $CurrentRunId are substituted inside expression literals; an in-out parameter is not

`'run/' || '$CurrentTaskId' || '/' || '$CurrentRunId'` in an Expression and the same tokens in a custom query arrive as the v2 task id and the numeric run id, so every row can carry real run lineage without hard-coded ids. An in-out parameter behaves differently: inside a custom query `$$p_scope_list` is replaced anywhere (also inside quotes), but in an Expression a quoted `'$$p_scope_list'` stays literal text; reference it unquoted (`'...' || $$p_scope_list || '...'`). The task exposes each in-out parameter's `currentValue` (v2 GET mttask -> edit `inOutParameters[].currentValue` -> POST), so one mapping serves any scope (one region, a list, ALL) without copies.

# Evidence

Run lineage read back from target rows; the quoted parameter wrote '$$p_scope_list' into a manifest (2026-11-01)[^evidence]

[^evidence]: Field evidence
