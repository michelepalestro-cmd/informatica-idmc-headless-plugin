---
type: "IDMC Lesson"
title: "A 62-task linear taskflow took about 21 minutes; the same tasks as a DAG at concurrency 4 about 5.5 minutes"
description: "Per-task overhead is about 20 s regardless of data size, so the lever for a long linear chain is concurrency, and the floor is the longest dependent chain."
tags: ["migration", "perf"]
x-idmc-id: "L-MIG-056"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A 62-task linear taskflow took about 21 minutes; the same tasks as a DAG at concurrency 4 about 5.5 minutes

Per-task overhead is about 20 s regardless of data size, so the lever for a long linear chain is concurrency, and the floor is the longest dependent chain. Record the new baseline in the target during validation. Newer evidence: [L-CDI-300](../cdi/L-CDI-300.md).

# Evidence

timing comparison from a dependency-DAG stage plan (2026-09-29)[^evidence]

[^evidence]: Field evidence
