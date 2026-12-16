---
type: "IDMC Lesson"
title: "Keep the Process Server off on a second agent that shares a host"
description: "The on-agent CAI Process Server binds 7080/7443, internal ports such as 7005 and 14479, and an embedded Postgres on 5432."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-016"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Keep the Process Server off on a second agent that shares a host

The on-agent CAI Process Server binds 7080/7443, internal ports such as 7005 and 14479, and an embedded Postgres on 5432. On a host that already runs an agent and a Postgres it clashes, and a first agent's pre-start guard that refuses while 7005/14479 are held would then fail. If CAI can run on the hosted Cloud Server, leave the Process Server deselected on the second agent. Other engines picked free ports (the second agent skipped a port the first one held). Diff `ss -ltnp` before and after each service lands.

# Evidence

Host watch showed no port clash with the Process Server off (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
