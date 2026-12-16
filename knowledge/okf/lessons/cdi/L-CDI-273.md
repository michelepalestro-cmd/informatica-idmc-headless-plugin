---
type: "IDMC Lesson"
title: "Fix a replacing-engine table with Array/Map columns through CDI: conform in transformations, write a scalar staging batch, merge with the target's Post SQL"
description: "A replacing table (ClickHouse ReplacingMergeTree by version) needs whole rows on every fix, but six of its columns were Array/Map types that a JDBC V2 writer cannot round-trip, and a partial insert would have reset them…"
tags: ["cdi", "pattern"]
x-idmc-id: "L-CDI-273"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Fix a replacing-engine table with Array/Map columns through CDI: conform in transformations, write a scalar staging batch, merge with the target's Post SQL

A replacing table (ClickHouse ReplacingMergeTree by version) needs whole rows on every fix, but six of its columns were Array/Map types that a JDBC V2 writer cannot round-trip, and a partial insert would have reset them to defaults. Pattern that worked: the Source only selects and orders; Expression / Aggregator + sorted Joiner / Rule Specifications / Expression conform the values and add steward reason codes and IDMC lineage; the target writes one scalar row per key to a staging table (version = run start in epoch seconds); the target's Post SQL (writerAttrs rt 'Post SQL' plus the transformation's Post SQL property) runs one INSERT INTO <table> SELECT s.* REPLACE (f.col AS col, ..., f.version AS version) FROM <table> AS s FINAL INNER JOIN (latest staging batch) AS f USING the key WHERE f.version > s.version, so the complex columns never leave the warehouse. The staging table keeps every batch (the IDMC user had SELECT/INSERT but no TRUNCATE), and the merge picks max(version). Take an undo copy first. A same-source self-join needs Sorters on both sides and a sorted Joiner, or the session hangs ([L-CDI-106](../cdi/L-CDI-106.md)).

# Evidence

1,790-row registry: one run, 1,790 rows in/out, 17 s; 221 scopes and 258 statuses conformed, 12 shared names disambiguated, all rows re-stamped with the real mapping/task/run ids; Array/Map columns identical before and after (1,790 / 570 / 570) (2026-11-02)[^evidence]

[^evidence]: Field evidence
