---
type: "IDMC Lesson"
title: "Keep the process engine off on a second agent that shares a host"
description: "The on-agent process engine binds 7080/7443, internal ports (7005, 14479) and its embedded PostgreSQL."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-074"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Keep the process engine off on a second agent that shares a host

The on-agent process engine binds 7080/7443, internal ports (7005, 14479) and its embedded PostgreSQL. On a host that already runs an agent with a process engine (and possibly an application Postgres), a second engine clashes, and the first agent's start guard refuses while those ports are taken. If CAI runs on the Cloud Server, deselect the process engine on the second agent, and diff `ss -ltnp` before and after each service lands.

# Evidence

no port clash through a migration with two agents on one host (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
