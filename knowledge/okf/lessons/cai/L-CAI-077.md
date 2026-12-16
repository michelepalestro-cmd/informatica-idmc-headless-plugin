---
type: "IDMC Lesson"
title: "CAI entitlement shows in agent engines and PROCESS objects, not in the login products list"
description: "The v3 login `products[]` can list only \"Integration Cloud\" while CAI is entitled and running."
tags: ["cai", "overturned"]
x-idmc-id: "L-CAI-077"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-21"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-21"}]
stale_after: "2027-01-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI entitlement shows in agent engines and PROCESS objects, not in the login products list

The v3 login `products[]` can list only "Integration Cloud" while CAI is entitled and running. Proof comes from `GET /api/v2/agent/details/<agentId>` listing `process-engine` ("Process Server"), PROCESS objects in `GET /public/core/v3/objects?q=type=='PROCESS'`, or `GET .../active-bpel/rt` listing deployed services. Application Integration comes with Integration Cloud rather than as a separate product. Supersedes [L-CAI-108](../cai/L-CAI-108.md).

# Evidence

54-68 deployed processes listed (2026-07-25); agent engine lists read (2026-07-05 and 2026-09-21)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-108](../cai/L-CAI-108.md)
