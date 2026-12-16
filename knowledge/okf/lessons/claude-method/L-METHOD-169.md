---
type: "IDMC Lesson"
title: "Delegate only fully-specified catalog calls to smaller models"
description: "Keep intent classification, synthesis, trust scoring, root cause and the final answer in the main model."
tags: ["claude-method", "pattern"]
x-idmc-id: "L-METHOD-169"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delegate only fully-specified catalog calls to smaller models

Keep intent classification, synthesis, trust scoring, root cause and the final answer in the main model. Delegate single search/details calls with fully determined parameters to a small model, and multi-step chains that need interpretation between steps to a mid model; skip delegation entirely in short conversations (1-2 turns, 1-2 calls).

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
