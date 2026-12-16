---
type: "IDMC Lesson"
title: "Stage a risky CAI cutover so the one unproven publish runs first, with a parallel test path and an undo for every step"
description: "When a cutover depends on an asset type that has failed to publish before in the org (here a Data Access Service Connector, L-CAI-139), stage everything offline, then make the runbook's first IDMC step a publish test of…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-150"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Stage a risky CAI cutover so the one unproven publish runs first, with a parallel test path and an undo for every step

When a cutover depends on an asset type that has failed to publish before in the org (here a Data Access Service Connector, [L-CAI-139](../cai/L-CAI-139.md)), stage everything offline, then make the runbook's first IDMC step a publish test of only that asset; if it fails, stop with nothing live changed and pick a fallback (the database's REST layer, a JDBC app connection, or a vendor case). Put stand-ins in their own folder, expose the new path on parallel URLs before switching the live ones, keep the old implementation running until the last step, and write each step's check and undo. Messages wait in Kafka during the switch, so a short pause loses nothing.

# Evidence

package of 67 assets staged; runbook 60-75 min with a 10-15 min pause on the live path and a 10-15 min undo; first IDMC step = connector publish test (2026-10-12)[^evidence]

[^evidence]: Field evidence
