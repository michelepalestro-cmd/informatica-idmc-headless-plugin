---
type: "IDMC Lesson"
title: "A reaped lease left a critical-path step with no owner: when a lease expires, reassign its open steps explicitly"
description: "In a timed run to 'tables ready', the owning session's lease on the target database and IDMC project was reaped at midnight while one step (Certified address verification of a few million records across several regions,…"
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-142"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A reaped lease left a critical-path step with no owner: when a lease expires, reassign its open steps explicitly

In a timed run to 'tables ready', the owning session's lease on the target database and IDMC project was reaped at midnight while one step (Certified address verification of a few million records across several regions, then re-gating them) was still assigned to it; the timeline then showed that step as 'needs an owner' and ready slipped. A reaper that frees locks must also list the steps the expired lease owned and post them for reassignment (or hand them to the lead), not just release the objects. Refines [L-METHOD-062](../claude-method/L-METHOD-062.md).

# Evidence

Lease reaped 00:00Z; a few million records without the step; readiness 05:15Z without it vs 06:00Z with it (2026-11-03)[^evidence]

[^evidence]: Field evidence
