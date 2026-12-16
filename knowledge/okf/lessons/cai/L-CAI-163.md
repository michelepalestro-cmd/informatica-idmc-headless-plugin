---
type: "IDMC Lesson"
title: "Anonymous processes published to a Secure Agent answer with no login on the agent's process-engine port: keep that port local and front any screen with an authenticating proxy"
description: "A process with anonymous access published to an agent can be called by anyone who reaches the agent host's process-engine port (`http://<agent-host>:7080/process-engine/public/rt/<process>`), with no IDMC login."
tags: ["cai", "security"]
x-idmc-id: "L-CAI-163"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Anonymous processes published to a Secure Agent answer with no login on the agent's process-engine port: keep that port local and front any screen with an authenticating proxy

A process with anonymous access published to an agent can be called by anyone who reaches the agent host's process-engine port (`http://<agent-host>:7080/process-engine/public/rt/<process>`), with no IDMC login. A final security sweep found three such demo processes reachable on the host's internal port. Bind or firewall the port so only local callers reach it. When a static web page must call processes, route it through a reverse proxy on the host that enforces basic auth or SSO and forwards only an allow-listed set of process names (one `POST /cai/<process>` route). Add allowed users or groups to any process that is not meant to be public. Refines [L-CAI-038](../cai/L-CAI-038.md).

# Evidence

3 anonymous processes flagged in the hygiene sweep; process engine answered on 7080 and 7443 on the host; proxy route checked with caddy adapt (2026-10-09, 2026-10-12)[^evidence]

[^evidence]: Field evidence
