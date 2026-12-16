---
type: "IDMC Lesson"
title: "Cap parallel task fan-out at about the host's vCPU count"
description: "Mapping tasks on a small agent host are CPU-bound."
tags: ["agent", "perf", "462"]
x-idmc-id: "L-AGENT-019"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cap parallel task fan-out at about the host's vCPU count

Mapping tasks on a small agent host are CPU-bound. Staged fan-out at concurrency 4 on a 4-vCPU host shared by two agents roughly halved lane times (a 16-task lane 462 s -> 215 s; sign-up to golden record about 5 min -> 93 s). Going wider risks contention and DTM heap pressure.

# Evidence

Measured lane times before and after (2026-09-29)[^evidence]

[^evidence]: Field evidence
