---
type: "IDMC Lesson"
title: "Mapping-task pre- and post-processing commands are set headless with v2 preProcessingCmd / postProcessingCmd; flat-file sources are validated before the pre-command runs"
description: "GET /api/v2/mttask/<id> omits the fields when they are empty."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-218"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-06"}]
stale_after: "2027-02-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Mapping-task pre- and post-processing commands are set headless with v2 preProcessingCmd / postProcessingCmd; flat-file sources are validated before the pre-command runs

GET /api/v2/mttask/<id> omits the fields when they are empty. POST the task object back (drop createTime, updateTime, lastRunTime, createdBy, updatedBy) with preProcessingCmd and postProcessingCmd set to shell commands, then read back to confirm. The commands run on the Secure Agent host as the agent's OS user: pre before the mapping, post after a successful run (a failed run skips post). Two traps: (1) the task validates every flat-file source object BEFORE the pre-processing command runs; a missing file fails the run at once with 'Object <file> is not valid: ... File [<dir>/<file>] does not exist', so a pre-command that generates the source files needs them (headers are enough) to exist already; (2) re-importing the mapping in OVERWRITE mode keeps the task and its commands. This gives a headless script step around a mapping without an advanced taskflow Command Task (whose publish is UI-only).

# Evidence

One headless build of a multi-flow mapping (flat-file sources, Snowflake lookups and targets) on a Linux Secure Agent, adapter version 10.4 (build 872), five runs (2026-10-06)[^evidence]

[^evidence]: Field evidence
