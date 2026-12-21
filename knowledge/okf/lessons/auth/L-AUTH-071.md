---
type: "IDMC Lesson"
title: "Deployed engines, not a 404, decide what an org can run"
description: "Never infer entitlement from a 404 or from `products[]`."
tags: ["auth", "law", "404"]
x-idmc-id: "L-AUTH-071"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-05"}]
stale_after: "2026-11-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Deployed engines, not a 404, decide what an org can run

Never infer entitlement from a 404 or from `products[]`. The ground truth for deployed capability is `GET <serverUrl>/api/v2/agent/details/<agentId>` with `agentEngines[].agentEngineStatus.appname` on every agent (a fully enabled agent ran 17 engines, a base agent 8); earlier "not provisioned" verdicts for Database Ingestion, DAM, the CAI Process Server and API Manager came from wrong paths. With no agent installed, entitlement is unresolved, not disproven.

# Evidence

agentEngines[] listed DBMI, DAM and CAI engines running while the 404s were wrong paths (2026-07-05)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AUTH-087](../auth/L-AUTH-087.md)
