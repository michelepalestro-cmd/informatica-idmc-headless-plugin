---
type: "IDMC Lesson"
title: "Sharding lanes by a hash of the whole row can drop rows silently: ClickHouse's cityHash64(*) is NULL when any column is NULL"
description: "A lane filter `WHERE cityHash64(*) % N = k` leaves every row that has a NULL in any Nullable column out of all N shards, because the hash of a tuple with a NULL is NULL and `NULL % N = k` is never true."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-286"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Sharding lanes by a hash of the whole row can drop rows silently: ClickHouse's cityHash64(*) is NULL when any column is NULL

A lane filter `WHERE cityHash64(*) % N = k` leaves every row that has a NULL in any Nullable column out of all N shards, because the hash of a tuple with a NULL is NULL and `NULL % N = k` is never true. No error is raised and each lane's counts look clean. Shard on a key that is never NULL (the table's sort or primary key, or coalesce each argument), and reconcile the shard totals against the source count before trusting a sharded load. Other engines: check whether the row-hash expression you shard or sample on can return NULL before using it (see [L-DQ-099](../dq-profiling/L-DQ-099.md) for a portable sample key).

# Evidence

Rows missing from hash-sharded capture lanes, found during reconciliation; shards re-keyed on the sort key (2026-11-01)[^evidence]

[^evidence]: Field evidence
