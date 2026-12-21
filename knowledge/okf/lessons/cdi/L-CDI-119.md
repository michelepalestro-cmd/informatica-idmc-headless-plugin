---
type: "IDMC Lesson"
title: "Consolidation: 11 mappings replaced 40 tasks; lanes of 16, 19 and 62 tasks became 7, 11 and 23 jobs"
description: "Each consolidated mapping ran in 28–87 s, while each task it replaced ran in 8–60 s, about 20 s of it fixed."
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-119"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Consolidation: 11 mappings replaced 40 tasks; lanes of 16, 19 and 62 tasks became 7, 11 and 23 jobs

Each consolidated mapping ran in 28–87 s, while each task it replaced ran in 8–60 s, about 20 s of it fixed. For example, one ingest mapping (85 s) replaced 6 raw tasks of 34–38 s each. Fewer tasks also meant fewer jobs against the monthly cap and a shorter critical path. In production, after the live lanes moved to consolidated mappings (one ingest per source group, one golden-record mapping with many targets, key-sync or insert/update writers) and the 1 s BigQuery writer poll interval was added to every generated target ([L-CDI-200](../cdi/L-CDI-200.md)): the per-record lane went from 16 tasks (98-108 s) to 7 jobs (84-96 s average, 82 s fastest), the activity lane from 19 tasks to 11 (about 145-159 s), and the full refresh from 62 tasks (about 20 min) to 23 jobs (258-358 s; 6.7 min before the poll-interval fix). Jobs per full-lane run fell from 63 to 24 against the monthly cap. A 59-transformation golden-record mapping with 11 targets ran a median 65 s (55-79 s, 27 of 27 successful); ingest mappings that read a source once and write several targets ran a median 24-41 s; single-target marts 8-27 s. Without the poll-interval setting the consolidated mappings were slower than expected, because each BigQuery target paid up to about 9 s of polling. Each step was accepted only with parity 0/0 against the old outputs ([L-CDI-141](../cdi/L-CDI-141.md)) plus an independent check, and the replaced tasks were deleted only after 24 h green ([L-CDI-142](../cdi/L-CDI-142.md)). The same mappings also ran 1.6-3x faster after the agent host went from 4 to 8 vCPU, but the poll-interval fix landed the same day, so the two effects are not separable.

# Evidence

measured runs per mapping and per replaced task; lane wall-clock before the swap, after it and after the poll-interval re-import (2026-09-30); 711 job runs over 24 h with 2 failures and per-mapping medians from the activity log (2026-10-01)[^evidence]

[^evidence]: Field evidence
