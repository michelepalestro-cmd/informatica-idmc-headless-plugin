---
type: "IDMC Lesson"
title: "Engineering a mapping generator you can trust: byte-identical regression, lint, a scratch-only live suite and skeptic checks"
description: "When several copies of a generator have drifted, merge them into one stdlib-only package and prove it compiles every existing spec to byte-identical IMF (normalized diff = 0) before changing anything."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-125"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Engineering a mapping generator you can trust: byte-identical regression, lint, a scratch-only live suite and skeptic checks

When several copies of a generator have drifted, merge them into one stdlib-only package and prove it compiles every existing spec to byte-identical IMF (normalized diff = 0) before changing anything. Add a lint that encodes the runtime traps already paid for ([L-CDI-159](../cdi/L-CDI-159.md)). Prove new shapes in a live suite that writes only to a scratch folder and scratch datasets, runs one job at a time under a file lock, keeps a job ledger with a hard cap per change, and checks each scenario with independent SQL assertions (two-way keyed diff: only_target = only_reference = mismatch = 0). Then let separate skeptic agents recompute the expected results from the seed data and from warehouse time travel, and accept a PASS only if none of them can refute it ([L-METHOD-046](../claude-method/L-METHOD-046.md)).

# Evidence

71 of 71 legacy specs byte-identical; 9 of 9 scenarios exact on a real agent using 27 jobs of a 52-job cap; 8 skeptic agents refuted 0 PASS results[^evidence]

[^evidence]: Field evidence
