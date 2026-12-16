---
type: "IDMC Lesson"
title: "Interim collectors should emit an explicit 'unavailable' signal, not a green zero"
description: "While a native MDM runtime is not live, a collector should self-detect the 404 and emit an explicit unavailable metric (for example `mdm.run.available=0` with a reason) rather than a zero that renders green, and switch…"
tags: ["mdm", "gotcha", "404"]
x-idmc-id: "L-MDM-054"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Interim collectors should emit an explicit 'unavailable' signal, not a green zero

While a native MDM runtime is not live, a collector should self-detect the 404 and emit an explicit unavailable metric (for example `mdm.run.available=0` with a reason) rather than a zero that renders green, and switch to native telemetry automatically once real jobs appear.

# Evidence

collector emitting an honest unavailable signal (2026-07-04)[^evidence]

[^evidence]: Field evidence
