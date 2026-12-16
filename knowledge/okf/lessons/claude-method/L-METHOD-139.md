---
type: "IDMC Lesson"
title: "Validate your own DQ evaluator before reporting it: an empty canonical column read as 'no address' and a script name was accepted as lineage"
description: "A home-built DQ/DG evaluator produced a first scorecard whose address checks were wrong (it read an empty, not-yet-filled canonical column as 'no address'), and its lineage check passed rows whose lineage was just a scr…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-139"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Validate your own DQ evaluator before reporting it: an empty canonical column read as 'no address' and a script name was accepted as lineage

A home-built DQ/DG evaluator produced a first scorecard whose address checks were wrong (it read an empty, not-yet-filled canonical column as 'no address'), and its lineage check passed rows whose lineage was just a script name. It also flagged 6 'duplicate' groups that were different feeds sharing one name. Seed each check with a known-good and a known-bad row, require real runtime ids for lineage, inspect a sample behind every headline number before sharing it, and set aside (do not quietly overwrite) a run found wrong.

# Evidence

First run discarded and re-run (~13 min); 'duplicates' renamed, nothing merged; after the fix IDMC's rule score matched the evaluator exactly on one table (2026-11-02)[^evidence]

[^evidence]: Field evidence
