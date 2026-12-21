---
type: "IDMC Lesson"
title: "REST-triggered jobs can start on the agent's job-poll cadence"
description: "On one agent in August 2026, mapping tasks started over REST began on a roughly 3-minute job-poll cadence, so 15 serial tasks took about 45 minutes, and the activity log lagged the DIS statistics by minutes."
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-058"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# REST-triggered jobs can start on the agent's job-poll cadence

On one agent in August 2026, mapping tasks started over REST began on a roughly 3-minute job-poll cadence, so 15 serial tasks took about 45 minutes, and the activity log lagged the DIS statistics by minutes. September measurements on another agent showed about 20 s of fixed cost per task (DTM ~14 s plus ~5 s dispatch), so the cadence is agent- or configuration-dependent. A completion detector should also watch the target, not only the activity log.

# Evidence

~45 min for 15 serial tasks (2026-08-20); ~20 s fixed cost per task (2026-09-28)[^evidence]

[^evidence]: Field evidence
