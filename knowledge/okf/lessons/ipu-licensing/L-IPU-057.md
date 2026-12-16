---
type: "IDMC Lesson"
title: "Watch for a licence or entitlement change headless: diff the per-org licence record and the agents' engine lists, and alert on content, not updateTime"
description: "Licence changes that matter (a new package such as the data gateway, a lifted job limit, a new edition) arrive without notice and are partly invisible (limits read -1 and the job cap does not appear), so poll instead of…"
tags: ["ipu-licensing", "recipe"]
x-idmc-id: "L-IPU-057"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Watch for a licence or entitlement change headless: diff the per-org licence record and the agents' engine lists, and alert on content, not updateTime

Licence changes that matter (a new package such as the data gateway, a lifted job limit, a new edition) arrive without notice and are partly invisible (limits read -1 and the job cap does not appear), so poll instead of re-checking by hand. Every 10 min: `GET /public/core/v3/license/org/<orgIdV3>` (v3 session; the 22-character id, [L-AUTH-073](../auth/L-AUTH-073.md)), normalizing `customLicenses[]` to licenseDef|licenseType|startDate|expirationDate and `assignedEditions[]` to edition|startDate|expirationDate and keeping `updateTime` separately; then for each agent `GET /api/v2/agent/details/<agentId>`, mapping `agentEngines[].agentEngineStatus.appname` to `status`. Diff a normalized fingerprint against the stored snapshot, append any change to a log and send one notification per change. `updateTime` changes while every licence and edition stays identical, so alert on content and report an updateTime-only change as information. The decisive signal that an entitlement reached a Secure Agent is a new engine in the agent details (or a looping service leaving RESTARTING), because a licence line alone deploys nothing ([L-AGENT-097](../agent/L-AGENT-097.md), [L-AGENT-098](../agent/L-AGENT-098.md)). Read-only; nothing in IDMC changes.

# Evidence

Watcher every 10 min from 2026-09-30 with one push per change: it recorded an updateTime-only change with the same 6 licences and 8 editions, and a later data-gateway licence appeared as a new RUNNING engine on every agent within about 10 minutes[^evidence]

[^evidence]: Field evidence
