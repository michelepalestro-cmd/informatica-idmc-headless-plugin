---
type: "IDMC Lesson"
title: "A runtime environment is a network position: choose it by where the data lives"
description: "Hosted Agent: runs inside Informatica, nothing to install, SaaS-to-SaaS only where the connector supports it; it cannot reach a private network, and a connection bound to it creates with 200 and then cannot see a privat…"
tags: ["agent", "decision", "404"]
x-idmc-id: "L-AGENT-036"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A runtime environment is a network position: choose it by where the data lives

Hosted Agent: runs inside Informatica, nothing to install, SaaS-to-SaaS only where the connector supports it; it cannot reach a private network, and a connection bound to it creates with 200 and then cannot see a private host. Secure Agent group: a host you own; the only option that reaches a private database; you own patching, disk, RAM and uptime. Serverless runtime: Informatica-managed compute inside your own AWS or Azure account (your VPC/VNet, subnets and an IAM role); it cannot reach other clouds or data centres, bills IPUs per runtime-hour, and its creation is UI-only (`/public/core/v3/serverlessRuntimeEnvironments` and `/api/v2/serverlessRuntimeEnvironment` both 404 while a control call proves the plane).

# Evidence

Vendor runtime docs plus live 404s (2026-07-26)[^evidence]

[^evidence]: Field evidence
