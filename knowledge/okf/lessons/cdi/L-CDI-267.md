---
type: "IDMC Lesson"
title: "JDBC V2 reading ClickHouse fails 'Premature EOF' when back-pressure stalls the reader longer than ClickHouse's 30 s HTTP send timeout"
description: "A long sorted read (millions of rows) into a mapping whose writer is slower than the reader stalls the JDBC V2 reader once the DTM buffers are full."
tags: ["cdi", "error"]
x-idmc-id: "L-CDI-267"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# JDBC V2 reading ClickHouse fails 'Premature EOF' when back-pressure stalls the reader longer than ClickHouse's 30 s HTTP send timeout

A long sorted read (millions of rows) into a mapping whose writer is slower than the reader stalls the JDBC V2 reader once the DTM buffers are full. If a stall lasts longer than ClickHouse's `http_send_timeout` (30 s; it applies only in the server's default profile and needs a server restart to change, so a query SETTINGS clause does not help), ClickHouse aborts the query ('Timeout exceeded while writing to socket (..., 30000 ms)' or 'Broken pipe') and the session fails minutes later with `java.io.IOException: Premature EOF` after processing what was already buffered. Fix: read through a buffering reverse proxy (nginx `proxy_buffering on` with a `proxy_max_temp_file_size` larger than the result, on a big disk) so the database can always send at full speed, or keep the downstream as fast as the read. nginx sizes take only k/m suffixes here: `200g` is rejected and the proxy crash-loops; write `204800m`. Newer evidence: [L-DQ-148](../dq-profiling/L-DQ-148.md).

# Evidence

Two runs died after 1.9M and 9.9M rows with the server-side timeout in system.query_log; the same read passed after the proxy temp limit was raised from 512 MB (2026-11-01)[^evidence]

[^evidence]: Field evidence
