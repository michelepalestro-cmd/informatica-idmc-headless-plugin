---
type: "IDMC Lesson"
title: "A containerized agent must use Docker service names, not 127.0.0.1, in connection hosts"
description: "When the agent runs in a container on a Docker network, `127.0.0.1` or `localhost` in a connection points at the agent container itself."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-025"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-18"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-18"}]
stale_after: "2026-12-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A containerized agent must use Docker service names, not 127.0.0.1, in connection hosts

When the agent runs in a container on a Docker network, `127.0.0.1` or `localhost` in a connection points at the agent container itself. Use the Docker network aliases of the database containers (for example `postgres:5432`). Prove reachability from inside the agent container (for example a `/dev/tcp/<host>/<port>` probe) before debugging the connection.

# Evidence

Tests green after switching to the aliases (2026-08-18)[^evidence]

[^evidence]: Field evidence
