---
type: "IDMC Lesson"
title: "Prove what actually wrote the data before crediting IDMC"
description: "Keep an explicit evidence layer per capability (IDMC-native output versus an equivalent built in warehouse SQL or scripts)."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-043"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Prove what actually wrote the data before crediting IDMC

Keep an explicit evidence layer per capability (IDMC-native output versus an equivalent built in warehouse SQL or scripts). Check the warehouse's query history for the writer (service identity, program name, statement shape): Python or ODBC clients with no Informatica engine signature mean the data was written outside IDMC. Confirm which schema the running tasks actually write (a hand-loaded look-alike can hold stale rows), audit wrapper scripts for side-channel DDL (TRUNCATE or DROP over ODBC around each run), and classify claims as REAL, FACADE (defined, never ran), NOT IDMC (SQL or scripts) or DISCONNECTED. A task reporting SUCCESS with `successTargetRows == 0` is a failure (treat a missing count as unknown, not zero). Newer evidence: [L-CDI-295](../cdi/L-CDI-295.md). Newer evidence: [L-MDM-087](../mdm/L-MDM-087.md), [L-METHOD-159](../claude-method/L-METHOD-159.md).

# Evidence

One audit found about 15% of 697 org assets load-bearing and a task reporting success with 0 rows in its target[^evidence]

[^evidence]: Field evidence
