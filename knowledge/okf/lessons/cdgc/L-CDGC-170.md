---
type: "IDMC Lesson"
title: "A catalog rule occurrence that binds a decimal-input rule to a text column is skipped without an error: bind a typed view column"
description: "A RuleInstance whose rule specification takes a decimal input, bound to a text (VARCHAR) column of a raw landing table, was accepted by publish and sync (L-CDGC-161) but never scored: the source's Data Quality run ended…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-170"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A catalog rule occurrence that binds a decimal-input rule to a text column is skipped without an error: bind a typed view column

A RuleInstance whose rule specification takes a decimal input, bound to a text (VARCHAR) column of a raw landing table, was accepted by publish and sync ([L-CDGC-161](../cdgc/L-CDGC-161.md)) but never scored: the source's Data Quality run ended PARTIAL_COMPLETED with no message in the job tree, no profiling job for that table on the agent and no value on the RuleInstance. A view over the same table with `TRY_TO_NUMBER(<col>, 18, 4)` as a numeric column (non-numbers become NULL and fail a 'filled in' rule), cataloged by a Metadata Extraction and bound instead (view columns are `...~com.infa.odin.models.relational.ViewColumn`), scored on the next run although the view was never profiled. Bind rules to columns of the rule's input type.

# Evidence

text-column occurrence: no score after a PARTIAL_COMPLETED run; typed-view occurrence: 98.63 % (73 rows, 1 failed) after a COMPLETED run[^evidence]

[^evidence]: Field evidence
