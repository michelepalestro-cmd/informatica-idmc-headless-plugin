---
type: "IDMC Lesson"
title: "Prove a table migration inside IDMC: per-dataset units and an order-free checksum on both sides, joined by one reconcile mapping that writes a status row per dataset"
description: "For each legacy dataset measure, read-only and throttled (2 threads, a memory cap), its rows, distinct units and a checksum = sum(hash(unit key)) mod 2^64, which ignores row order, plus the table's last modification tim…"
tags: ["migration", "pattern"]
x-idmc-id: "L-MIG-086"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Prove a table migration inside IDMC: per-dataset units and an order-free checksum on both sides, joined by one reconcile mapping that writes a status row per dataset

For each legacy dataset measure, read-only and throttled (2 threads, a memory cap), its rows, distinct units and a checksum = sum(hash(unit key)) mod 2^64, which ignores row order, plus the table's last modification time. Stage these legacy stats as a flat file on the agent. The target-side SQL for the same measures comes from a run parameter file (`$$TGT_SQL`, see the parameter-file lesson) and counts a unit only when all its chunks are present. One mapping joins legacy stats (master outer, so datasets missing on the target still appear) to target stats; an Expression sets reconciled / mismatch / mismatch_source_changed (the legacy table changed after capture) / missing_target and writes one control row per dataset per run with run lineage ($CurrentTaskId / $CurrentRunId) and record_version = run id, so the latest run wins. Exact duplicate rows collapse into one record in a lossless capture keyed by row hash: record count() against the distinct row-hash count on the legacy side so the multiset stays provable. A linear taskflow runs the reconcile and the dictionary refresh together. The first two runs over 116 datasets gave 108 reconciled, 5 changed at the source and 3 real mismatches, which turned 'is everything there?' into a list of three datasets to inspect. Newer evidence: [L-MIG-091](../migration/L-MIG-091.md).

# Evidence

Two reconcile runs covering 116 legacy datasets: 108 reconciled, 5 mismatch_source_changed, 3 mismatch (2026-11-01)[^evidence]

[^evidence]: Field evidence
