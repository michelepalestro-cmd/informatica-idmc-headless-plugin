---
type: "IDMC Lesson"
title: "A target org reuses its own build of a bundle template; a TmplPatternRuleImpl failure passed on rerun"
description: "After an org-to-org import, tasks bind to the target's copy of the bundle template, which can be a different build from the source's."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-005"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A target org reuses its own build of a bundle template; a TmplPatternRuleImpl failure passed on rerun

After an org-to-org import, tasks bind to the target's copy of the bundle template, which can be a different build from the source's. One task failed once with "Cannot propagate link rule of type TmplPatternRuleImpl between Expression and IUpdateStrategyNode5" and succeeded on a plain rerun. Rerun before debugging, and validate each task once after an import.

# Evidence

one failure, then a successful plain rerun[^evidence]

[^evidence]: Field evidence
