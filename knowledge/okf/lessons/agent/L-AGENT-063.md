---
type: "IDMC Lesson"
title: "Dangling plugin XML symlinks make every profile run die with 'DTM process terminated unexpectedly'"
description: "Profiling uses a Java transformation, and DIS parses every XML file in the rdtm plugin folders."
tags: ["agent", "workaround"]
x-idmc-id: "L-AGENT-063"
x-idmc-kind: "WORKAROUND"
generated: {"by": "idmc-mp/kb", "at": "2026-09-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-16"}]
stale_after: "2027-01-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Dangling plugin XML symlinks make every profile run die with 'DTM process terminated unexpectedly'

Profiling uses a Java transformation, and DIS parses every XML file in the rdtm plugin folders. When every profile run fails with 'Internal error. The DTM process terminated unexpectedly' while other mappings succeed, and the import log (`<agent_home>/apps/Data_Integration_Server/logs/s_profiling_*_import.log`) stops at 'Post validation on imported plug-ins... Error encountered while Parsing file', look for dangling `*.xml` symlinks in the rdtm plugin folders, rename them out of the way and restart the agent. The earlier theory that there were too many tables was wrong.

# Evidence

Import-log parse error located; the blocker was recorded as resolved (2026-09-04 to 2026-09-16)[^evidence]

[^evidence]: Field evidence
