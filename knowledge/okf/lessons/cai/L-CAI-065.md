---
type: "IDMC Lesson"
title: "Process-engine JDBC drivers go in <agent_home>/apps/process-engine/ext"
description: "For CAI JDBC connections that run on an agent, the process engine loads driver jars from `<agent_home>/apps/process-engine/ext` when the connection's \"JDBC Jar Directory\" is left blank; otherwise point that field at any…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-065"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Process-engine JDBC drivers go in <agent_home>/apps/process-engine/ext

For CAI JDBC connections that run on an agent, the process engine loads driver jars from `<agent_home>/apps/process-engine/ext` when the connection's "JDBC Jar Directory" is left blank; otherwise point that field at any directory. Supply either the jar directory or the driver class name.

# Evidence

vendor JDBC connector guide ch.2; the directory confirmed on an agent (2026-07-26)[^evidence]

[^evidence]: Field evidence
