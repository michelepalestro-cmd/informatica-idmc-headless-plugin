---
type: "IDMC Lesson"
title: "Parity checks: the same watermark, both directions, never a wider tolerance"
description: "A source-versus-target parity check run before the latest sync completes fails on timing, not data: force the sync and wait, or compare both sides at the same watermark."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-053"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-14"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Parity checks: the same watermark, both directions, never a wider tolerance

A source-versus-target parity check run before the latest sync completes fails on timing, not data: force the sync and wait, or compare both sides at the same watermark. Compare row counts both ways plus `EXCEPT DISTINCT` on `to_json_string(struct(<common cols>))` in both directions (or a multiset `GROUP BY` on that JSON) with run-time columns excluded; pin snapshot-table reads to the latest snapshot timestamp; read the drift direction (extras with nothing missing means the manifest is stale, not a gap); run a full delete-aware reload after purges, because incremental appends never propagate deletes; never widen tolerances or set test floors equal to today's actuals. Newer evidence: [L-DQ-147](../dq-profiling/L-DQ-147.md).

# Evidence

Flaky parity failures eliminated; a migration's landing parity was 14/14 exact[^evidence]

[^evidence]: Field evidence
