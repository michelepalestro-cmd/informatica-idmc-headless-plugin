---
type: "IDMC Lesson"
title: "A shell helper that wraps `docker exec -i` swallows a while-loop's stdin, and a trailing `grep -v` makes a successful DDL look failed"
description: "Two shell traps from database maintenance scripts: (1) a helper like `chq() { docker exec -i <container> clickhouse-client ...; }` called inside `while read x; do ...; done < list` reads the rest of the list as its own…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-115"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A shell helper that wraps `docker exec -i` swallows a while-loop's stdin, and a trailing `grep -v` makes a successful DDL look failed

Two shell traps from database maintenance scripts: (1) a helper like `chq() { docker exec -i <container> clickhouse-client ...; }` called inside `while read x; do ...; done < list` reads the rest of the list as its own stdin, so the loop runs once; pass `</dev/null` to the helper inside loops. (2) a helper that filters noise with `| grep -v <pattern>` returns exit 1 when the output is empty, so a DDL that worked (and printed nothing) is reported as failed; use `grep -v ... || true` only around the filter, and check the statement's own result. Related: `pkill -f <script path>` over a remote shell kills your own ssh command ([L-METHOD-113](../claude-method/L-METHOD-113.md)). Refines [L-ENV-036](../environment-ops/L-ENV-036.md).

# Evidence

Seen in the storage-consolidation scripts (2026-10-29)[^evidence]

[^evidence]: Field evidence
