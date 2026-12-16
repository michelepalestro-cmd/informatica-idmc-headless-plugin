---
type: "IDMC Lesson"
title: "Why one OOM kill stops every agent engine: a systemd unit with Restart=no and the default OOMPolicy=stop"
description: "On the agent host whose whole unit went 'failed' after one JVM was OOM-killed (L-AGENT-101), `systemctl show infaagent` read `Restart=no` and `OOMPolicy=stop` (the systemd default): systemd stops the entire unit when an…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-108"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Why one OOM kill stops every agent engine: a systemd unit with Restart=no and the default OOMPolicy=stop

On the agent host whose whole unit went 'failed' after one JVM was OOM-killed ([L-AGENT-101](../agent/L-AGENT-101.md)), `systemctl show infaagent` read `Restart=no` and `OOMPolicy=stop` (the systemd default): systemd stops the entire unit when any process in it is OOM-killed and then does not restart it. When you write the unit, add a drop-in with `OOMPolicy=continue` (so the agent core can respawn the killed JVM without taking down the other engines and CDC) plus `Restart=on-failure` and `RestartSec=30` as a backstop, then `systemctl daemon-reload` (no restart needed). The drop-in itself has not been exercised by a real OOM yet. Refines [L-AGENT-101](../agent/L-AGENT-101.md).

# Evidence

Unit settings read back on the host after the 2026-10-19 OOM incident; independent review of the fix (2026-10-19)[^evidence]

[^evidence]: Field evidence
