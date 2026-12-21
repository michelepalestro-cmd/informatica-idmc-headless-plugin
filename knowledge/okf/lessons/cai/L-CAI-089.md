---
type: "IDMC Lesson"
title: "Phase CAI adoption from low-risk async edges to payments last, with flags and fallbacks"
description: "Validate each phase in every environment (dev-green is not prod-green): foundations and a reachability spike, a zero-risk async slice, inbound webhooks (payment webhooks last, keeping signature checks over the raw body)…"
tags: ["cai", "process"]
x-idmc-id: "L-CAI-089"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-01"}]
stale_after: "2026-10-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Phase CAI adoption from low-risk async edges to payments last, with flags and fallbacks

Validate each phase in every environment (dev-green is not prod-green): foundations and a reachability spike, a zero-risk async slice, inbound webhooks (payment webhooks last, keeping signature checks over the raw body), outbound orchestration, then selected internal edges. Put each edge behind a feature flag with a direct fallback and a circuit breaker, start with low-volume edges because IPUs are per invocation, and remember that process logic is portable metadata while agents, connections, secrets and network reach vary per environment.

# Evidence

phased plan document (2026-07-01)[^evidence]

[^evidence]: Field evidence
