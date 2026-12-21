---
type: "IDMC Lesson"
title: "An external runner starting an address-verification mapping every few minutes at ~4,800 addresses per run burned ~728 jobs a day, on track for ~22,000 a month against a ~10,000 org cap"
description: "A script outside IDMC re-imported the verification mapping with new key bounds and started it every few minutes; no IDMC schedule showed that cadence, so the burn was visible only by counting activity-log entries per ta…"
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-064"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-12"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An external runner starting an address-verification mapping every few minutes at ~4,800 addresses per run burned ~728 jobs a day, on track for ~22,000 a month against a ~10,000 org cap

A script outside IDMC re-imported the verification mapping with new key bounds and started it every few minutes; no IDMC schedule showed that cadence, so the burn was visible only by counting activity-log entries per task per day. Each run handled only about 4,800 addresses, so millions of results cost about 2,000 jobs in four days, plus four certified-mode shard tasks. It also paid twice: hundreds of thousands of addresses had already verified in an earlier run, and most of the rest were retries of rows that had failed or come back unresolved and could not improve (no house number, placeholder street). At the monthly cap every Data Integration job in the org stops ([L-IPU-041](../ipu-licensing/L-IPU-041.md)). Fix: few large runs, select inputs by anti-join on stored results ([L-CDI-283](../cdi/L-CDI-283.md)), classify and route unfixable failures to review instead of re-calling ([L-DQ-129](../dq-profiling/L-DQ-129.md)), and count jobs per task per day in a daily check. Refines [L-CDI-283](../cdi/L-CDI-283.md).

# Evidence

One day: 728 jobs (572 verifier runs + 156 shard runs); runs/day 57, 1,060, 504, 406 over four days; millions of results (one per entity) over about 2,000 run ids; hundreds of thousands previously verified; most of the rest previously unverified, failed or unresolved[^evidence]

[^evidence]: Field evidence
