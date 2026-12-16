---
type: "IDMC Lesson"
title: "Agent-group CAI failover: per-node engine database, stateless round-robin, republish after moving DR agents"
description: "Each Secure Agent's process engine keeps metadata and instance state in its own embedded PostgreSQL, so an agent group load-balances only stateless processes; stateful and long-running instances stay on the node that st…"
tags: ["agent", "fact"]
x-idmc-id: "L-AGENT-137"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Agent-group CAI failover: per-node engine database, stateless round-robin, republish after moving DR agents

Each Secure Agent's process engine keeps metadata and instance state in its own embedded PostgreSQL, so an agent group load-balances only stateless processes; stateful and long-running instances stay on the node that started them and do not fail over when it dies. For a site failure, the guide's runbook is: stop the primary agents, move the standby agents into the primary group in Administrator, sync `apps/process-engine/ext` (JDBC drivers, connector jars, keystores) and `apps/Data_Integration_Server/ext` beforehand, then republish the CAI designs so the moved agents hold the deployed plans. Treat it as a design guide from 2019: test the steps in your own org.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
