---
type: "IDMC Lesson"
title: "Fleet shape: domain specialists, gap-fillers only, a tracker reconciled against reality"
description: "Give each specialist agent a domain label and a generated worklist of the issues carrying it, plus the runbook and hard rules; contention drops to near zero."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-079"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Fleet shape: domain specialists, gap-fillers only, a tracker reconciled against reality

Give each specialist agent a domain label and a generated worklist of the issues carrying it, plus the runbook and hard rules; contention drops to near zero. Do not start a second competing fleet on a board a live fleet is draining: add gap-fillers only on projects with no live lease, with distinct doer ids, told to skip leased issues. Agents over-claim UI blockers, so require proof that no API or CLI path exists before accepting UI-only. Periodically audit the board cluster by cluster against live reality, applying only high-confidence corrections with an evidence comment; fix misclassification in the classifier itself (with tests) rather than by hand-editing labels, and look items up by name because other actors may renumber them. Newer evidence: [L-METHOD-137](../claude-method/L-METHOD-137.md).

# Evidence

A board went from 11 to 241 Done jointly with no collisions; 50 audited corrections applied with comments[^evidence]

[^evidence]: Field evidence
