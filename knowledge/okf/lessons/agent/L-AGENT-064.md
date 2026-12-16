---
type: "IDMC Lesson"
title: "A containerized agent registers under the container hostname"
description: "In a container, the agent registers in IDMC under the container's hostname."
tags: ["agent", "law"]
x-idmc-id: "L-AGENT-064"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-08"}]
stale_after: "2027-01-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A containerized agent registers under the container hostname

In a container, the agent registers in IDMC under the container's hostname. Set `hostname: <agent-name>` in docker-compose to control the visible agent name; otherwise the container id becomes the name. A hostname left over from another project keeps that identity in the org.

# Evidence

docker inspect hostname matched the agent name in the org (2026-09-08)[^evidence]

[^evidence]: Field evidence
