---
type: "IDMC Lesson"
title: "Use adversarial, refute-only verification for figures and blocker lists"
description: "For numbers someone will act on, run an independent read-only recompute that re-parses the raw sources without importing the build script, plus reviewers told only to refute the result from raw documents; for large fact…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-046"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Use adversarial, refute-only verification for figures and blocker lists

For numbers someone will act on, run an independent read-only recompute that re-parses the raw sources without importing the build script, plus reviewers told only to refute the result from raw documents; for large fact tables run two passes (adjudicate every cell, then a skeptic defends the current value) and change a cell only when both agree. For boards that claim many items are blocked, assign one verifier per cluster to refute each block with a live probe. When two audits disagree, investigate and report the stricter one, especially the one the stakeholder sees. Before executing an IDMC plan, do the same against the live captures, not just the plan text: discovery lanes write FACTS, GAPS and RISKS tagged with provenance (live, kb or inferred) and the evidence path, several independent critics tag their findings blocker, major or minor with evidence and a fix, and an authoritative decisions list overrides the plan wherever they differ. In one plan 4 critics found 5 blockers and 46 majors, including a job-budget guard that could not see profile runs or catalog jobs ([L-IPU-055](../ipu-licensing/L-IPU-055.md)), a catalog source to be cloned with DQ automation on ([L-CDGC-152](../cdgc/L-CDGC-152.md)) and a host-protection step ordered after the run it was meant to protect. Newer evidence: [L-METHOD-131](../claude-method/L-METHOD-131.md).

# Evidence

Refute-only reviewers caught a 1x-versus-2x modelling error; of 145 claimed blocks about 44 were false; two scanners read 8/8 and 4/6 until reconciled; 4 critic passes over a plan built from 8 read-only discovery lanes found 5 blockers and 46 majors, each traced to a raw capture (2026-10-03)[^evidence]

[^evidence]: Field evidence
