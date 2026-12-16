---
type: "IDMC Lesson"
title: "Nightly batch with a source that can be down: append its Bronze with a run id, read the latest run, and let its taskflow steps continue on error"
description: "A truncate pre-SQL empties the Bronze table before the source is read, so a failed read leaves nothing and every decision downstream goes blank."
tags: ["cdi", "pattern"]
x-idmc-id: "L-CDI-240"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Nightly batch with a source that can be down: append its Bronze with a run id, read the latest run, and let its taskflow steps continue on error

A truncate pre-SQL empties the Bronze table before the source is read, so a failed read leaves nothing and every decision downstream goes blank. Append instead (no presql), stamp each row with the run id, and read QUALIFY IDMC_RUN_ID = MAX(IDMC_RUN_ID) OVER () (per table, before any join); set stopOnError = false on those steps only. A failed read then writes nothing, the batch processes what is already archived, and Monitor shows the failed step honestly. Keep truncate-and-reload for Silver and Gold, which are rebuilt from Bronze every run.

# Evidence

taskflow 10 steps: the 2 source steps failed (login), 8 SUCCESS, decisions unchanged (6/6)[^evidence]

[^evidence]: Field evidence
