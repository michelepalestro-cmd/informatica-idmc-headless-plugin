---
type: "IDMC Lesson"
title: "Rebuild a derived table into a staging table and swap atomically: truncate-then-insert left it empty every night when the insert ran out of memory"
description: "A nightly step did TRUNCATE and then one INSERT ..."
tags: ["environment-ops", "pattern"]
x-idmc-id: "L-ENV-106"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-08-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-02"}]
stale_after: "2026-11-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rebuild a derived table into a staging table and swap atomically: truncate-then-insert left it empty every night when the insert ran out of memory

A nightly step did TRUNCATE and then one INSERT ... SELECT over the whole source with FINAL; the insert exceeded the server memory cap, the truncate had already succeeded, and the derived provenance table sat at 1 row (it should hold hundreds of millions) for days while the job log said 'FAIL' only in a file nobody read. Fix: build per partition (`... FINAL WHERE <partition_key> = '<value>'` merges one partition at a time) into `<table>_staging`, then `EXCHANGE TABLES <table> AND <table>_staging` only if the row count clears a floor; the live table is never empty. For heavy ad-hoc counts on such tables use `uniq()` (HLL) or per-partition aggregation; a global `uniqExact` over hundreds of millions of ids exceeded a 1.86 GB per-user limit. The same staging-and-swap rule applies to any IDMC target that is fully rebuilt (write to a staging table, swap with the target's Post SQL).

# Evidence

Derived table at 1 row after two nights of failures; per-partition rebuild about 15 min without hitting the cap; true size hundreds of millions of rows (2026-08-02)[^evidence]

[^evidence]: Field evidence
