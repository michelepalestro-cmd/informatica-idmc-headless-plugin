---
type: "IDMC Lesson"
title: "Before calling agent status stale or a connection test a false pass, check whether the same agent identity now runs on another host"
description: "After an agent's install directory was copied to a bigger host (L-AGENT-102) and the old host stopped and disabled, one session saw the old host down, IDMC still reporting every engine RUNNING and v2 connection tests an…"
tags: ["claude-method", "pattern"]
x-idmc-id: "L-METHOD-154"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Before calling agent status stale or a connection test a false pass, check whether the same agent identity now runs on another host

After an agent's install directory was copied to a bigger host ([L-AGENT-102](../agent/L-AGENT-102.md)) and the old host stopped and disabled, one session saw the old host down, IDMC still reporting every engine RUNNING and v2 connection tests answering 200, and concluded that the status was stale and that tests pass with the agent stopped. Both were wrong: the same agent id was running on the new host, so the status and tests were real. Another session was then told to restart the agent on the OLD host, which would have put two hosts on one agent identity. Before acting on 'agent down' or 'status stale', read the agent's reported host/IP from the v2 agent details, compare it with the host you are inspecting, and ask whether a migration is in progress; never start a second copy of an agent identity. Refines [L-AGENT-068](../agent/L-AGENT-068.md).

# Evidence

Old host stopped 06:25-06:28Z; new host active 06:29Z with 10/10 engines; tests at 06:37Z 200 were the new host; the restart on the old host was cancelled (2026-10-19)[^evidence]

[^evidence]: Field evidence
