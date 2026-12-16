---
type: "IDMC Lesson"
title: "A subagent that reads for minutes before writing can die with nothing: brief restarts to write skeleton outputs early and cap the reading"
description: "Three parallel build subagents died after about 3 minutes of reading source and left no files."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-152"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-14"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-14"}]
stale_after: "2027-02-11"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A subagent that reads for minutes before writing can die with nothing: brief restarts to write skeleton outputs early and cap the reading

Three parallel build subagents died after about 3 minutes of reading source and left no files. The restarts succeeded with four brief additions: create the output skeletons (README, build notes, config example) within the first ~15 tool calls and fill them in afterwards; read for at most ~40 tool calls before writing; write a per-lane keys file (name, meaning, where to get it, no values) for the coordinator to merge; and finish with compile, `--help` and secret-gate checks. Partial progress then survives a crash, and the coordinator resumes from files instead of from scratch. Refines [L-METHOD-127](../claude-method/L-METHOD-127.md).

# Evidence

2026-10-14: 3 lanes died with zero output; the restarts finished in 25-40 minutes each with gates CLEAN; final bundle 572 files, 132 Python files compiled, 60 scripts answered --help[^evidence]

[^evidence]: Field evidence
