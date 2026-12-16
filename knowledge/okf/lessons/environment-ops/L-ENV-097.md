---
type: "IDMC Lesson"
title: "Reach a database that only listens on localhost from a Secure Agent on another host: a reverse SSH tunnel started by the database host"
description: "When the source database is bound to 127.0.0.1 on its own VM and the Secure Agent runs elsewhere, the database host keeps a reverse SSH tunnel (`ssh -N -R 127.0.0.1:<port>:127.0.0.1:<dbport> <tunnel-user>@<agent-host>`…"
tags: ["environment-ops", "route"]
x-idmc-id: "L-ENV-097"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reach a database that only listens on localhost from a Secure Agent on another host: a reverse SSH tunnel started by the database host

When the source database is bound to 127.0.0.1 on its own VM and the Secure Agent runs elsewhere, the database host keeps a reverse SSH tunnel (`ssh -N -R 127.0.0.1:<port>:127.0.0.1:<dbport> <tunnel-user>@<agent-host>` under a systemd unit with restart) to the agent host. The tunnel user there has no shell and a key restricted with `permitlisten="127.0.0.1:<port>"`; the agent host's firewall allows SSH only from the database host. The IDMC connection uses host 127.0.0.1 and port <port>, so no database port or cloud firewall rule opens. Batch reads and a PostgreSQL CDC job ran through it; if the agent moves, repoint the tunnel and the allow-list. Refines [L-CDGC-199](../cdgc/L-CDGC-199.md).

# Evidence

28 mapping tasks and two CDC jobs ran through the tunnel; survived an agent host move (2026-10-16, 2026-10-19)[^evidence]

[^evidence]: Field evidence
