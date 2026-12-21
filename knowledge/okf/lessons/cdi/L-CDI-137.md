---
type: "IDMC Lesson"
title: "Parity SQL: counts plus two-way EXCEPT DISTINCT on JSON-serialized rows"
description: "For each table pair: - compare `count(*)` on both sides; - compare `count(*) FROM (SELECT to_json_string(struct(<common cols>)) FROM a EXCEPT DISTINCT SELECT ..."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-137"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Parity SQL: counts plus two-way EXCEPT DISTINCT on JSON-serialized rows

For each table pair: - compare `count(*)` on both sides; - compare `count(*) FROM (SELECT to_json_string(struct(<common cols>)) FROM a EXCEPT DISTINCT SELECT ... FROM b)` in both directions; - for duplicates, compare multisets: `GROUP BY` the JSON string with `count(*)`; - exclude run-time columns (`run_at, ingested_at, run_id, loaded_at, computed_at, refreshed_at, ...`); - for a mismatch, diff per column on the join key, with two sample rows for the first differing column.

# Evidence

"all identical" or per-table diff counts drove every cutover decision[^evidence]

[^evidence]: Field evidence
