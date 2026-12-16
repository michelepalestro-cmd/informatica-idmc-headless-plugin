---
type: "IDMC Lesson"
title: "External runner: dependency waves, single-writer lock, guards and one lineage row per run"
description: "Before linear taskflows owned execution, a runner executed each cycle's tasks from outside IDMC: - dependency waves (landing, then raw, then medallion), in parallel within a wave; - a single-writer lock so overlapping c…"
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-102"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# External runner: dependency waves, single-writer lock, guards and one lineage row per run

Before linear taskflows owned execution, a runner executed each cycle's tasks from outside IDMC: - dependency waves (landing, then raw, then medallion), in parallel within a wave; - a single-writer lock so overlapping cron runs never interleave; - a long-text capacity guard and a 255-character truncation guard; - one lineage row per run in a runs table. Every task still ran in IDMC through `POST /api/v2/job`. Measured: 46 tasks and about 1.5M rows in 12–13 min per cycle. Newer evidence: [L-CDI-294](../cdi/L-CDI-294.md).

# Evidence

the first live cycle 46/46 SUCCESS in 13 min; about 1.48M rows per cycle[^evidence]

[^evidence]: Field evidence
