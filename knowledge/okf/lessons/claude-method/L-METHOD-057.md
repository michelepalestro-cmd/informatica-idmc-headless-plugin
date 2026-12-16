---
type: "IDMC Lesson"
title: "A read-only IDMC health suite and smoke gate"
description: "Useful read-only verifier lanes: catalog and classification coverage, catalog-config parity across environments, access review, CAI process inventory, Secure Agent health scoped to one runtime environment, endpoint reac…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-057"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A read-only IDMC health suite and smoke gate

Useful read-only verifier lanes: catalog and classification coverage, catalog-config parity across environments, access review, CAI process inventory, Secure Agent health scoped to one runtime environment, endpoint reachability, IPU metering, observability parity, lineage and profiling freshness. Chain them into one read-only gate (no runs, scans or IPU) that classifies tracked, expected non-greens as AMBER and exits non-zero only on unexpected RED; in an application release gate keep lanes that depend on IDMC schedules advisory so platform cadence cannot flap the core gate. Exclude verifiers whose dependencies are unreachable from the test host instead of letting them skip silently. After any agent, selection or pipeline change, run one read-only sweep scoped to 'since <change time T>': agents (`GET /api/v2/agent`, then per agent `GET /api/v2/agent/<id>`, skipping `active: false` agents whose engine lists are stale, and `GET /api/v2/agent/details/<id>` listing every engine not RUNNING); runs (`GET /api/v2/activity/activityLog?rowLimit=1000`, count runs since T by state and print each failed or warning run with its error, and check that the oldest returned row is older than T or page with `offset`); `GET /api/v2/activity/activityMonitor?details=true`; `GET /api/v2/schedule`; each CDC job; the minutes since the last write of each landed table (`__TABLES__`) and the real-time leg's failures and p50 from its decision table; host free memory. Run it in every org that shares the host, then time one real end-to-end story hop by hop; a green sweep is evidence only for the window it covered ([L-METHOD-041](../claude-method/L-METHOD-041.md)).

# Evidence

A clean fast run 1757/0; a release gate 3034/0 with the IDMC lanes advisory; used after a 17-service selection change: it surfaced the non-RUNNING engines per agent in both orgs, the failed runs since the change, CDC state and warehouse freshness in one pass (2026-09-30)[^evidence]

[^evidence]: Field evidence
