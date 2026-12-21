---
type: "IDMC Lesson"
title: "Libraries installed into a running agent container are lost on recreate"
description: "Packages installed with dnf/rpm inside a running agent container live on its writable layer and vanish on `docker compose down -v` or any recreate; the agent volume usually persists only the agent home (for example `/ho…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-065"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-03"}]
stale_after: "2027-01-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Libraries installed into a running agent container are lost on recreate

Packages installed with dnf/rpm inside a running agent container live on its writable layer and vanish on `docker compose down -v` or any recreate; the agent volume usually persists only the agent home (for example `/home/infa/infaagent`), not `/usr/lib64`. `docker restart` keeps them, so restart but never recreate such a container, and make the fix durable in the Dockerfile (dnf packages in the install list; offline RPMs such as the EL7 libidn copied into the build context and installed with `rpm -ivh --nodeps`).

# Evidence

Volume mounted only the agent home (2026-08-19); session rule (2026-09-03)[^evidence]

[^evidence]: Field evidence
