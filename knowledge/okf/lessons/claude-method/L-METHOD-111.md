---
type: "IDMC Lesson"
title: "Patch generated queries with a marked wrapper, not by editing strings other patch steps anchor on"
description: "When a chain of idempotent patch scripts edits the same generated artefact, a later step that rewrites an earlier step's REPLACEMENT text makes the earlier step abort on the next run ('anchor found 0 times'), so a keepe…"
tags: ["claude-method", "pattern"]
x-idmc-id: "L-METHOD-111"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Patch generated queries with a marked wrapper, not by editing strings other patch steps anchor on

When a chain of idempotent patch scripts edits the same generated artefact, a later step that rewrites an earlier step's REPLACEMENT text makes the earlier step abort on the next run ('anchor found 0 times'), so a keeper that re-applies the chain raises an alert. Prefer a wrapper that leaves the inner text intact: `/* marker */ select o.* replace (<new expr> as col) from (/*i*/ <original> /*i*/) o`, re-built from the inner text on every run. When a later text edit is unavoidable, teach the earlier step to accept the new text as 'already applied'. A step that must CHANGE text it wrote before needs in-place old-to-new edits; 'exists, so SKIP' never updates. Always prove: the chain on the live artefact gives 0 aborts and output identical to input.

# Evidence

2 earlier steps aborted after a text edit; fixed by acceptance markers; wrappers never broke an anchor[^evidence]

[^evidence]: Field evidence
