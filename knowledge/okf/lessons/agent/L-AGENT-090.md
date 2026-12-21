---
type: "IDMC Lesson"
title: "Only one Process Server per host: the web ports are static"
description: "Two agents on one host can each move their Process Server's embedded Postgres to its own port (L-AGENT-089), but 7005 (shutdown), 7080 and 7443 are static."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-090"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Only one Process Server per host: the web ports are static

Two agents on one host can each move their Process Server's embedded Postgres to its own port ([L-AGENT-089](../agent/L-AGENT-089.md)), but 7005 (shutdown), 7080 and 7443 are static. Whichever Process Server starts first owns them, and the other stays in ERROR. Pick the agent whose org runs the CAI processes, and leave the other one's Process Server down or deselected. This refines [L-AGENT-016](../agent/L-AGENT-016.md): a second agent can run the Process Server when the first one's is off. The Cloud Integration Hub processor binds a static API port too (`server.api.port=19443`): a second agent with CIH selected restart-loops (11 restarts seen, log 'The Tomcat connector configured to listen on port 19443 failed to start'). As the agent user set a free port (for example 19447) in `<agent_home>/apps/CIHProcessor/<version>/conf/application.properties`, restart the service, and re-apply it from the same root cron guard that re-applies the Process Server ports, because an upgrade re-extracts the package with the default.

# Evidence

Target Process Server holding 7005/7080 while the other agent's stayed in ERROR (2026-09-30); a CIH restart loop on port 19443 cleared by moving the port, with no restart for the rest of the soak (11 samples) (2026-09-30)[^evidence]

[^evidence]: Field evidence
