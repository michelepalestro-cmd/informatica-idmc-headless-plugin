---
type: "IDMC Lesson"
title: "Under a monthly job cap, budget a test round by write waves, not by stories"
description: "With event lanes that coalesce (a minimum gap between runs of a lane, L-CDI-128), events that land within one burst share one lane run, so a QA round costs per write wave, not per story."
tags: ["ipu-licensing", "process"]
x-idmc-id: "L-IPU-058"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-02"}]
stale_after: "2027-01-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Under a monthly job cap, budget a test round by write waves, not by stories

With event lanes that coalesce (a minimum gap between runs of a lane, [L-CDI-128](../cdi/L-CDI-128.md)), events that land within one burst share one lane run, so a QA round costs per write wave, not per story. One event-lane run cost about 18 jobs: 129 stories run one by one would have cost about 1,750 jobs, while 42 priority stories grouped into 7 waves cost about 250, and three story rounds still burned about 294 jobs in 1.7 h. Rules: read the job budget before the first wave and after each one ([L-IPU-043](../ipu-licensing/L-IPU-043.md)); leave at least 3 minutes of quiet after a write wave so the lanes drain; put read-only checks in waves of their own (0 jobs); reuse retries of one story to cover double-submit stories instead of creating new identities; set a cap and a hard stop per round (for example 300 / 350); never run the round in a fast mode that removes the lane gap (every event then costs a full lane run, [L-IPU-054](../ipu-licensing/L-IPU-054.md)); probe SaaS storage headroom before the write waves and purge afterwards ([L-CONN-088](../connections/L-CONN-088.md)). When several sessions test one stack, give each a fixed write wave inside the hour ([L-METHOD-124](../claude-method/L-METHOD-124.md)). Rule-specification previews (for example from CLAIRE rule tests) also appear in the activity log as short `PreviewMapping_RULE_SPECIFICATION` runs (~3 s); whether they count against the cap was not verified.

# Evidence

Planned and costed against the orchestrator's job ledger: about 18 jobs per lane run, 7 waves of 42 stories about 250 jobs against about 1,750 for 129 stories run singly; three rounds about 294 jobs in 1.7 h; 18 rule-spec preview rows in 24 h of activity log (2026-10-01/02)[^evidence]

[^evidence]: Field evidence
