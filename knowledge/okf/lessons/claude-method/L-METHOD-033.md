---
type: "IDMC Lesson"
title: "Entitlement comes from deployed engines, privileges and selections, never from products[] or a 404"
description: "Never conclude a capability is unlicensed from a REST probe or from the login `products[]` list, which is a launcher label (orgs that listed only \"Integration Cloud\" held catalog, CAI and ingestion capabilities)."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-033"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Entitlement comes from deployed engines, privileges and selections, never from products[] or a 404

Never conclude a capability is unlicensed from a REST probe or from the login `products[]` list, which is a launcher label (orgs that listed only "Integration Cloud" held catalog, CAI and ingestion capabilities). Read the engines on each agent (`GET /api/v2/agent/details/<agentId>`: `agentEngines[].appname` and `agentEngineStatus.status`), the privileges from the identity-service login, the runtime-environment service selections, and whether a real create call validates. With no agent installed, entitlement is unresolved, not disproven.

# Evidence

About 90 issues had been falsely escalated as buy-a-licence in one program; in another, 'no catalog entitlement' fell when catalog sources, scans and a glossary were created headless[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-METHOD-102](../claude-method/L-METHOD-102.md)
