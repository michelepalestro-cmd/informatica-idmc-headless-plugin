---
type: "IDMC Lesson"
title: "Probing a Secure Agent host without sudo gives false 'agent down' results: its listeners show as java, and its home is unreadable"
description: "On a VM where the agent runs as its own user, a non-root check found nothing: `ss -ltnp | grep infaagent` matches nothing because the agent's listeners belong to `java` processes, and the agent home owned by the agent u…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-122"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-16"}]
stale_after: "2027-01-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Probing a Secure Agent host without sudo gives false 'agent down' results: its listeners show as java, and its home is unreadable

On a VM where the agent runs as its own user, a non-root check found nothing: `ss -ltnp | grep infaagent` matches nothing because the agent's listeners belong to `java` processes, and the agent home owned by the agent user is unreadable to the login user, so log and app-directory checks fail too. Run host checks with `sudo` (or as the agent user), match processes by install path (`ps -eo pid,user,args | grep <agent_home>`) rather than by name, and confirm with `GET /api/v2/agent/details/<agentId>` engine states. Two audit 'anomalies' reversed once re-run with sudo.

# Evidence

2026-09-16: a non-sudo pass suggested the agent was missing; the sudo pass showed agentcore and its services running[^evidence]

[^evidence]: Field evidence
