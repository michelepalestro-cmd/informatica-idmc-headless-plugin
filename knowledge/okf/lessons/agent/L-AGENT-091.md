---
type: "IDMC Lesson"
title: "Data Access Management Agent/Proxy hang at 'Initializing TMS and CMS configuration services' when the org has no DAM configuration"
description: "When the Data Access Management services are selected in an org with no Cloud Data Access Management setup or entitlement behind them, each JVM starts cleanly (Tomcat up on a loopback port, 'Application status set to ru…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-091"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Data Access Management Agent/Proxy hang at 'Initializing TMS and CMS configuration services' when the org has no DAM configuration

When the Data Access Management services are selected in an org with no Cloud Data Access Management setup or entitlement behind them, each JVM starts cleanly (Tomcat up on a loopback port, 'Application status set to running'). Its last log line is always 'Initializing TMS and CMS configuration services'. About 3.5 min later the launcher exits with code 133 and the agent restarts it, indefinitely. The license read shows no Data Access Management entry. Vendor-hosted agents in such an org loop the same way, so ports, memory and host patches do not fix it. Either set up Data Access Management in the org (UI), or accept 'Not All Services Running' (see the deselect lesson in this file). Monitors should exclude these two services instead of alerting.

# Evidence

Loop on two customer-managed agents and one vendor-hosted agent; license read without a DAM entry (2026-09-30)[^evidence]

[^evidence]: Field evidence
