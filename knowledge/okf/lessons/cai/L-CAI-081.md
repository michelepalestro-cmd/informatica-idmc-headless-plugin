---
type: "IDMC Lesson"
title: "A publish can fail when the Process Server behind the target runtime is not running (hedged)"
description: "Recorded with the asset-path fix: publishes aimed at a runtime whose agent Process Server had never started failed."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-081"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A publish can fail when the Process Server behind the target runtime is not running (hedged)

Recorded with the asset-path fix: publishes aimed at a runtime whose agent Process Server had never started failed. The processes that then went live ran on the Cloud Server, so the path format is the proven fix and the dead engine is a probable contributor for agent-bound assets. Check engine health ([L-CAI-068](../cai/L-CAI-068.md)) before blaming the publish call.

# Evidence

recorded as a contributing cause (2026-09-24); not isolated by a controlled test [hedged][^evidence]

[^evidence]: Field evidence
