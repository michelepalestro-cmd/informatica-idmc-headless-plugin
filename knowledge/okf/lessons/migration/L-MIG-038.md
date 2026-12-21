---
type: "IDMC Lesson"
title: "Imported tasks bind to the target's own copy of a bundle template"
description: "Tasks built on an Add-On Bundle template reuse the target's installed copy, which can be a different build."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-038"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Imported tasks bind to the target's own copy of a bundle template

Tasks built on an Add-On Bundle template reuse the target's installed copy, which can be a different build. One task failed once with 'Cannot propagate link rule of type TmplPatternRuleImpl between Expression and IUpdateStrategyNode5' and passed on a plain rerun. Validate each migrated task once and rerun before debugging.

# Evidence

one transient failure, OK on rerun (2026-09-28)[^evidence]

[^evidence]: Field evidence
