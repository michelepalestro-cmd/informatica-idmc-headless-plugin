---
type: "IDMC Lesson"
title: "Rule out source-database blockers with one read-only diagnostic as the connection role"
description: "Before blaming the source database for failed scans or runs, run a read-only diagnostic as the exact IDMC connection role: role privileges and SELECT gaps, schema USAGE, row-level security policies, `statement_timeout`,…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-033"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-06-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-06-28"}]
stale_after: "2026-10-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rule out source-database blockers with one read-only diagnostic as the connection role

Before blaming the source database for failed scans or runs, run a read-only diagnostic as the exact IDMC connection role: role privileges and SELECT gaps, schema USAGE, row-level security policies, `statement_timeout`, lock and idle-in-transaction timeouts, `temp_file_limit`, plus live checks for blocked queries and long idle transactions during a scan.

# Evidence

0 blocked queries and 0 idle-in-transaction sessions during scans on 4 databases (2026-06-28)[^evidence]

[^evidence]: Field evidence
