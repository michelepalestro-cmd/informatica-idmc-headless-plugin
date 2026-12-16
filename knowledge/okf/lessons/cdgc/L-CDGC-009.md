---
type: "IDMC Lesson"
title: "Governance is org-scoped, not runtime-environment-scoped"
description: "Catalog sources, the published glossary, CLAIRE classifications, DQ rules and the MDM model belong to the org."
tags: ["cdgc", "law"]
x-idmc-id: "L-CDGC-009"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Governance is org-scoped, not runtime-environment-scoped

Catalog sources, the published glossary, CLAIRE classifications, DQ rules and the MDM model belong to the org. Two runtime environments in one org share one governance layer by construction; only RE-bound objects (agents, per-environment connections, task sets) and the warehouse each catalog source targets differ. Isolating governance between environments needs a second org.

# Evidence

Live probe: identical governance objects across two REs of one org; the governance diff was empty[^evidence]

[^evidence]: Field evidence
