---
type: "IDMC Lesson"
title: "Cap memory and threads inside every lane's source query: uncapped parallel JDBC V2 lanes exhausted the database and killed each other's long reads"
description: "Eleven capture lanes reading one ClickHouse server without per-query limits drove it to its 64 GiB server memory limit: one lane failed MEMORY_LIMIT_EXCEEDED and another session's long read died with 'Premature EOF' aft…"
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-292"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cap memory and threads inside every lane's source query: uncapped parallel JDBC V2 lanes exhausted the database and killed each other's long reads

Eleven capture lanes reading one ClickHouse server without per-query limits drove it to its 64 GiB server memory limit: one lane failed MEMORY_LIMIT_EXCEEDED and another session's long read died with 'Premature EOF' after 9.7M rows. Address-verification shard runs failed 'memory limit exceeded ... 72 GiB' (Code 241) until `SETTINGS max_threads = 4, max_memory_usage = 6000000000` was added to their source SQL. Rules that held: stream on a live production source (no GROUP BY over wide rows), cap memory and threads in the source query, allow external sort and group-by spill ([L-CDI-272](../cdi/L-CDI-272.md)), and run at most about 3 heavy lanes at once. The database's own concurrency limit is shared by loads, DQ and AV together: 32 concurrent queries on the target produced 'Too many simultaneous queries (max 32)' failures. The query-level caps here are ClickHouse SETTINGS; on other warehouses use the equivalent statement memory limits, resource groups or workload management. Newer evidence: [L-MIG-093](../migration/L-MIG-093.md).

# Evidence

Server memory limit hit with 11 lanes; 2 of about 70 shard runs failed Code 241; 10 runs failed on the 32-query concurrency limit (2026-11-01 to 2026-11-03)[^evidence]

[^evidence]: Field evidence
