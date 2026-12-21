---
type: "IDMC Lesson"
title: "A WARNING run that wrote 0 rows is a failure"
description: "State 2 (WARNING) means some rows were rejected."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-060"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A WARNING run that wrote 0 rows is a failure

State 2 (WARNING) means some rows were rejected. If `successTargetRows` is also 0, nothing was written: count it as FAILED in orchestration and alerts. A WARNING that wrote rows (e.g. one rejected SaaS row) can stay non-blocking.

# Evidence

orchestration code mapping state 2 + 0 rows to FAILED; a WARNING with 509/510 rows stayed non-blocking[^evidence]

[^evidence]: Field evidence
