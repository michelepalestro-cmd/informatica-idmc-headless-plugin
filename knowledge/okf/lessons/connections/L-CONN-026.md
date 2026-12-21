---
type: "IDMC Lesson"
title: "Containerized databases often bind a private interface, not localhost"
description: "Databases in containers commonly publish on a private IP, so every localhost port is closed and a connection sheet saying `localhost` fails."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-026"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Containerized databases often bind a private interface, not localhost

Databases in containers commonly publish on a private IP, so every localhost port is closed and a connection sheet saying `localhost` fails. Find the real bind address and credentials with `ss -ltnp`, `docker ps --format '{{.Names}}\t{{.Ports}}'` and `docker inspect -f '{{range .Config.Env}}{{println .}}{{end}}' <container>`. A host's login banner can show a different private address from the provider's API; trust `ss`.

# Evidence

Verified on-host (2026-07-26)[^evidence]

[^evidence]: Field evidence
