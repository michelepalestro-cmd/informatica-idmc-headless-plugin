---
type: "IDMC Lesson"
title: "Disable unconfigured services that crash-loop, per runtime environment"
description: "Data Access Management Agent and its Proxy often restart-loop when no policy proxy is configured (for example 950 restarts logging 'missing privitar.jdbcproxy.userWithConnectionPrivileges')."
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-046"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Disable unconfigured services that crash-loop, per runtime environment

Data Access Management Agent and its Proxy often restart-loop when no policy proxy is configured (for example 950 restarts logging 'missing privitar.jdbcproxy.userWithConnectionPrivileges'). The loop does not block Data Integration, metadata or connectivity, but the agent reports 'Not All Services Running'. If you do not use them, deselect them on that runtime environment only (selections route or Runtime Environments > Actions > Enable or Disable Services); the agent then reports Up and Running. Undo by selecting them again.

# Evidence

20/20 enabled services up after deselecting (2026-09-24); DI unaffected by the loop on two agents (2026-07-07)[^evidence]

[^evidence]: Field evidence
