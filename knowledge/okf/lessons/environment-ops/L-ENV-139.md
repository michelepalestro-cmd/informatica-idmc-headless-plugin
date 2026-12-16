---
type: "IDMC Lesson"
title: "A ReplacingMergeTree golden table read without FINAL returns superseded versions: readers counted about 13 % more rows than real entities"
description: "Golden tables on ClickHouse's replacing engine keep old row versions until a background merge, so count(), duplicate checks, DQ profiles and downstream readers that omit FINAL (or an argMax by version) see stale and dup…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-139"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-12"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A ReplacingMergeTree golden table read without FINAL returns superseded versions: readers counted about 13 % more rows than real entities

Golden tables on ClickHouse's replacing engine keep old row versions until a background merge, so count(), duplicate checks, DQ profiles and downstream readers that omit FINAL (or an argMax by version) see stale and duplicate rows. Measured: hundreds of thousands of unmerged versions in one table, and about 13 % more rows read without FINAL than with it in another. Run every acceptance gate with FINAL and cap memory/threads in SETTINGS (needs readonly=2 on read-only sessions, [L-ENV-112](../environment-ops/L-ENV-112.md)); list the table's readers in query_log and fix any that skip FINAL, including IDMC source queries. Refines [L-MDM-079](../mdm/L-MDM-079.md).

# Evidence

One table: hundreds of thousands more rows than distinct ids; golden table about 13 % more rows without FINAL than with it[^evidence]

[^evidence]: Field evidence
