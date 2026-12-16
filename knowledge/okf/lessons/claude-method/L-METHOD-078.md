---
type: "IDMC Lesson"
title: "Board hygiene: the queue, the labels, the terminal state and the measure"
description: "The actionable queue is open issues without a `blocked:*` label; each blocked label (or `needs:<person>-decision`) names the human or gate (ui-only, entitlement, decision, app-deploy, spend) and must not be re-ground."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-078"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Board hygiene: the queue, the labels, the terminal state and the measure

The actionable queue is open issues without a `blocked:*` label; each blocked label (or `needs:<person>-decision`) names the human or gate (ui-only, entitlement, decision, app-deploy, spend) and must not be re-ground. Set native priority as the do-order and mirror it in tier labels; end every issue in exactly one terminal state (Done, or a Blocked state that exists in every project) with a structured escalation comment (why blocked, what was done, plan after unblock); tag built-but-undeployed work as awaiting deploy rather than Done. Measure dispositioned issues (Done plus blocked-with-reason) over total, not the open count. When agents grow the board faster than they drain it, broadcast a convergence directive (finish or release before creating), and merge duplicate epics into one parent with pointer comments.

# Evidence

391 of 391 issues dispositioned in one fleet run; board-map comments explained the conventions[^evidence]

[^evidence]: Field evidence
