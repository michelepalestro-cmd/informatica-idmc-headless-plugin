---
type: "IDMC Lesson"
title: "Only Data Profiling launches the native DTM: profiling-only failures point at the agent"
description: "Metadata Extraction, Lineage, Data Quality and Classification run in the Java scanner and cloud services; Data Profiling launches the native `pmdtm` engine on the agent."
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-044"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Only Data Profiling launches the native DTM: profiling-only failures point at the agent

Metadata Extraction, Lineage, Data Quality and Classification run in the Java scanner and cloud services; Data Profiling launches the native `pmdtm` engine on the agent. If metadata is cataloged but zero columns are ever profiled, read the pmdtm exit code on the agent: 127 = a native library failed to load (e.g. `libidn.so.11` on Debian 12), 134 = SIGABRT, 137 = OOM. It was not a stuck job, readyToRun or auth. A source without the Data Profiling capability never profiles, and the native PostgreSQL connector skips json, enum and array columns (cast them in views added to the scope).

# Evidence

Exit-127 count matched the unprofiled sources; the library fix restored profiling[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-121](../cdgc/L-CDGC-121.md)
