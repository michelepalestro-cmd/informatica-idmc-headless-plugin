---
type: "IDMC Lesson"
title: "Licensed, entitled, selected and running are separate layers"
description: "Licensed: the contract record (Administrator > Licenses, its CSV export, `EffectiveLicenses()` `active[]`)."
tags: ["ipu-licensing", "law"]
x-idmc-id: "L-IPU-033"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Licensed, entitled, selected and running are separate layers

Licensed: the contract record (Administrator > Licenses, its CSV export, `EffectiveLicenses()` `active[]`). Entitled in the org: the privileges, feature flags and the services or connectors the runtime environment lets you select. Selected on a runtime environment: `enabled: true` in the selections. Deployed and running: `agentEngines[]` RUNNING, and resolvable only when a connection test or job passes. Each fails with a different signature; most 'licensing' problems turn out to be the selection or engine layer (no service selected, or the agent not ready).

# Evidence

Layer misdiagnosed on an org that held 321 licences (2026-07-26); selections made headless (2026-09-28)[^evidence]

[^evidence]: Field evidence
