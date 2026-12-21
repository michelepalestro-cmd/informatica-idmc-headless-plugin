---
type: "IDMC Lesson"
title: "A pre-start port guard must count only its own agent user's processes"
description: "A reaper that refuses to start the agent while ports 7005/14479 are held or any `*.mv.db` is open blocked every start once a second agent on the same host legitimately held 7005 (its Process Server) and its own metadata…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-096"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A pre-start port guard must count only its own agent user's processes

A reaper that refuses to start the agent while ports 7005/14479 are held or any `*.mv.db` is open blocked every start once a second agent on the same host legitimately held 7005 (its Process Server) and its own metadata H2 files. Scope the checks to the agent's OS user and install directory (processes owned by that user, files under its home).

# Evidence

Every start refused until the checks were scoped to the owning user (2026-09-30)[^evidence]

[^evidence]: Field evidence
