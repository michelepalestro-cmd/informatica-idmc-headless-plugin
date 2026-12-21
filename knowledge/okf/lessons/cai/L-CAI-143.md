---
type: "IDMC Lesson"
title: "A process published to a Secure Agent answers on the agent host, and ?swagger there returns its Swagger 2.0 document"
description: "A process deployed to an agent with anonymous access answered on `http://<agentHost>:7080/process-engine/public/rt/<ProcessApiName>` (https on 7443), and `GET` on the same URL with `?swagger` returned a Swagger 2.0 docu…"
tags: ["cai", "route"]
x-idmc-id: "L-CAI-143"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-09"}]
stale_after: "2027-02-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A process published to a Secure Agent answers on the agent host, and ?swagger there returns its Swagger 2.0 document

A process deployed to an agent with anonymous access answered on `http://<agentHost>:7080/process-engine/public/rt/<ProcessApiName>` (https on 7443), and `GET` on the same URL with `?swagger` returned a Swagger 2.0 document with the process description and its input fields. This proves the agent twin of [L-CAI-047](../cai/L-CAI-047.md) and the `?swagger` form of [L-CAI-032](../cai/L-CAI-032.md) for agent processes. The engine port 7080 is plain HTTP: keep 7080 and 7443 closed to outside networks and expose only the processes callers need, through a reverse proxy with authentication.

# Evidence

two agent-published processes answered 200 and 400, swagger 200 (2026-10-09)[^evidence]

[^evidence]: Field evidence
