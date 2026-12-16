---
type: "IDMC Lesson"
title: "Prove which host runs the agent before deleting one of several VMs"
description: "Match `InfaAgent.Id` in `<agent_home>/apps/agentcore/conf/infaagent.ini` (which also holds `MasterUrl=https://<domain>.informaticacloud.com` and the org id) with the agent id in IDMC, confirm the agent's Java processes,…"
tags: ["agent", "process"]
x-idmc-id: "L-AGENT-068"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Prove which host runs the agent before deleting one of several VMs

Match `InfaAgent.Id` in `<agent_home>/apps/agentcore/conf/infaagent.ini` (which also holds `MasterUrl=https://<domain>.informaticacloud.com` and the org id) with the agent id in IDMC, confirm the agent's Java processes, and check that the hosts in the org's connections match that VM's network. Deleting the wrong VM breaks every connection and task bound to that runtime. Newer evidence: [L-METHOD-154](../claude-method/L-METHOD-154.md).

# Evidence

Agent id and connection-host match before a VM deletion (2026-07-06)[^evidence]

[^evidence]: Field evidence
