---
type: "IDMC Lesson"
title: "Deploy a Process Developer BPR to CAI: Console Deployed Assets, or the ActiveBpelDeployBPR service on cloud and agents"
description: "Custom automated steps built in Informatica Process Developer (Eclipse) ship as a `.bpr` archive."
tags: ["cai", "route"]
x-idmc-id: "L-CAI-204"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Deploy a Process Developer BPR to CAI: Console Deployed Assets, or the ActiveBpelDeployBPR service on cloud and agents

Custom automated steps built in Informatica Process Developer (Eclipse) ship as a `.bpr` archive. Deploy it in Application Integration Console > Deployed Assets > Deploy, once to the Cloud Server and once to every Secure Agent that will run it, or post it to `https://<pod CAI host>/active-bpel/services/<orgId>/ActiveBpelDeployBPR` (cloud) and `http://<agentHost>:7080/process-engine/services/ActiveBpelDeployBPR` (agent). The design-time metadata for such steps is then imported as an ordinary service connector plus connection that only describe inputs and outputs and must never be called directly.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
