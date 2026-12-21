---
type: "IDMC Lesson"
title: "Process-object descriptions are single-line: import drops text after a line break"
description: "A transform that stamps versions into descriptions handles PROCESS_OBJECT descriptions separately, joining lines with spaces, because 'Process Objects support only line description import strips content after line break…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-186"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Process-object descriptions are single-line: import drops text after a line break

A transform that stamps versions into descriptions handles PROCESS_OBJECT descriptions separately, joining lines with spaces, because 'Process Objects support only line description import strips content after line break'. Processes, connections and connectors keep multi-line descriptions. When generating PROCESS_OBJECT XML, keep `<description>` to one line or expect it to be truncated on import.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
