---
type: "IDMC Lesson"
title: "A warehouse SQL master-record stand-in per domain while native MDM is gated"
description: "Until native MDM is usable, a SQL realisation per domain keeps 360 use cases moving: stage, normalize, cross-reference (source system, source key, match tier, score, trust), attribute-level survivorship, a steward queue…"
tags: ["mdm", "workaround"]
x-idmc-id: "L-MDM-050"
x-idmc-kind: "WORKAROUND"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A warehouse SQL master-record stand-in per domain while native MDM is gated

Until native MDM is usable, a SQL realisation per domain keeps 360 use cases moving: stage, normalize, cross-reference (source system, source key, match tier, score, trust), attribute-level survivorship, a steward queue, a reversible merge-override table, a serving view and validation. Keep one canonical table (other names are views, so they cannot drift), keep consumers on the stand-in's id so the producer can switch to native MDM, and keep it as the conformance oracle afterwards.

# Evidence

stand-ins rebuilt and scheduled for three domains (2026-07-04 to 2026-07-08)[^evidence]

[^evidence]: Field evidence
